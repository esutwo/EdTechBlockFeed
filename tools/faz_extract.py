#!/usr/bin/env python3
"""Nightly FortiAnalyzer extraction for the feed review (validated against
FortiAnalyzer 7.4 on 2026-12-15; see docs/faz-review-runbook.md).

Runs on a machine inside the district network that can reach FortiAnalyzer.
Pulls the last N hours of logs for the ESU feeds, reduces them to counts, and
writes one JSON file. Usernames, device names, MAC and IP addresses are
dropped in memory and never written: devices are only counted.

Configuration comes from a local JSON file OUTSIDE this repository (default
~/.config/esu-faz/config.json); the API key from a separate file (default
~/.faz_key). Neither is ever printed.

Standard library only.
    python3 tools/faz_extract.py --config ~/.config/esu-faz/config.json --out counts/2026-12-16.json
    python3 tools/faz_extract.py --check      # connection + one small query, prints counts only
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import hashlib
import json
import os
import re
import ssl
import sys
import time
import urllib.request
from pathlib import Path

SCHEMA = 1
DEFAULT_CONFIG = Path.home() / ".config" / "esu-faz" / "config.json"

# Fields read from each log row. Everything else, including user, unauthuser,
# srcname, srcmac, group and any free text, is ignored.
HOST_FIELDS = ("hostname", "qname")
KEEP = ("cat", "catdesc", "action", "url", "policyid", "policyname", "dstip", "dstport",
        "devid", "srcintf", "profile")


def load_config(path: Path) -> dict:
    cfg = json.loads(path.read_text())
    cfg.setdefault("verify_tls", True)
    cfg.setdefault("hours", 24)
    cfg.setdefault("page_size", 1000)
    cfg.setdefault("max_rows_per_query", 2_000_000)
    cfg.setdefault("top_n", 500)
    return cfg


class FAZ:
    """Minimal FortiAnalyzer JSON-RPC client (log search API, apiver 3)."""

    def __init__(self, cfg: dict):
        self.url = cfg["faz_url"].rstrip("/") + "/jsonrpc"
        key_path = Path(os.path.expanduser(cfg.get("key_file", "~/.faz_key")))
        self._key = key_path.read_text().strip()
        self.adom = cfg.get("adom", "root")
        self.page = cfg["page_size"]
        self.stall = cfg.get("stall_seconds", 600)  # give up on a search with no progress for this long
        self.ctx = ssl.create_default_context()
        if cfg.get("ca_file"):  # extra issuing certificates (PEM), e.g. when the server omits its intermediate
            self.ctx.load_verify_locations(os.path.expanduser(cfg["ca_file"]))
        if not cfg["verify_tls"]:  # only for a self-signed FortiAnalyzer certificate
            self.ctx.check_hostname = False
            self.ctx.verify_mode = ssl.CERT_NONE
        self._id = 0

    def call(self, method: str, params: dict) -> dict:
        self._id += 1
        body = json.dumps({"id": self._id, "jsonrpc": "2.0", "method": method,
                           "params": [params]}).encode()
        req = urllib.request.Request(self.url, data=body, method="POST", headers={
            "Content-Type": "application/json", "Authorization": f"Bearer {self._key}"})
        with urllib.request.urlopen(req, timeout=120, context=self.ctx) as r:
            out = json.loads(r.read())
        if "error" in out:
            raise RuntimeError(f"{method} {params.get('url')}: {out['error']}")
        res = out.get("result")
        if isinstance(res, list):  # some versions wrap results in a list
            res = res[0] if res else {}
        status = (res or {}).get("status", {})
        if isinstance(status, dict) and status.get("code") not in (None, 0):
            raise RuntimeError(f"{method} {params.get('url')}: {status}")
        return res or {}

    def search(self, logtype: str, flt: str, start: str, end: str, limit_rows: int):
        """Yield log rows (dicts) for one search, paging until complete."""
        base = f"/logview/adom/{self.adom}/logsearch"
        res = self.call("add", {"url": base, "apiver": 3, "logtype": logtype,
                                "device": [{"devid": "All_FortiGate"}],
                                "time-range": {"start": start, "end": end},
                                "filter": flt, "time-order": "desc"})
        tid = res.get("tid")
        if tid is None:
            raise RuntimeError(f"no task id for {logtype} search: {res}")
        # FortiAnalyzer scans lazily: while "percentage" is below 100 a page can
        # come back short (or empty) and "total-count" is still growing. Ask for
        # the same page again until it is full or the scan has finished, and
        # fail loudly if the scan stops making progress, so a slow search is
        # reported as an error instead of a silent undercount.
        offset = 0
        try:
            while offset < limit_rows:
                progress, since = None, time.monotonic()
                while True:
                    page = self.call("get", {"url": f"{base}/{tid}", "apiver": 3,
                                             "offset": offset, "limit": self.page})
                    rows = page.get("data") or []
                    pct = page.get("percentage", 100)
                    total = page.get("total-count", 0)
                    if len(rows) >= self.page or pct >= 100:
                        break
                    now_progress = (pct, total, page.get("scanned-logs"), len(rows))
                    if now_progress != progress:
                        progress, since = now_progress, time.monotonic()
                    elif time.monotonic() - since > self.stall:
                        raise RuntimeError(f"search stalled at {pct}% after {offset + len(rows)} of "
                                           f"at least {total} rows")
                    time.sleep(2)
                for row in rows[: limit_rows - offset]:
                    yield row
                offset += len(rows)
                if not rows or (pct >= 100 and offset >= total):
                    return
        finally:
            try:
                self.call("delete", {"url": f"{base}/{tid}", "apiver": 3})
            except Exception:  # noqa: BLE001  best effort
                pass


class Tally:
    """Counts only. A device is the pair (FortiGate, source address), hashed
    with a salt that exists only for this run, so counts can't be joined back
    to an address or across days."""

    def __init__(self):
        self.salt = os.urandom(16)
        self.rows = 0
        self.devices: set[str] = set()
        self.by_host: dict[str, list] = {}
        self.by_fw: collections.Counter = collections.Counter()
        self.by_hour: collections.Counter = collections.Counter()

    def _dev(self, row: dict) -> str:
        ident = f"{row.get('devid', '')}|{row.get('srcip', '')}"
        return hashlib.sha256(self.salt + ident.encode()).hexdigest()[:16]

    def add(self, row: dict, key: str):
        self.rows += 1
        d = self._dev(row)
        self.devices.add(d)
        b = self.by_host.setdefault(key, [0, set(), set()])
        b[0] += 1
        b[1].add(d)
        b[2].add(hashlib.sha256(self.salt + str(row.get("devid", "")).encode()).hexdigest()[:8])
        self.by_fw[hashlib.sha256(self.salt + str(row.get("devid", "")).encode()).hexdigest()[:8]] += 1
        t = str(row.get("time", ""))[:2]
        if t:
            self.by_hour[t] += 1

    def summary(self, top_n: int) -> dict:
        hosts = sorted(self.by_host.items(), key=lambda kv: (-len(kv[1][1]), -kv[1][0]))
        return {
            "blocks": self.rows,
            "devices": len(self.devices),
            "firewalls": len(self.by_fw),
            "hosts": len(self.by_host),
            "by_hour": dict(sorted(self.by_hour.items())),
            "top": [{"host": h, "blocks": v[0], "devices": len(v[1]), "firewalls": len(v[2])}
                    for h, v in hosts[:top_n]],
        }


def scrub(msg: str) -> str:
    """Error text goes into the output file: drop account names and addresses
    that FortiAnalyzer puts in its messages."""
    msg = re.sub(r"\b(user|userfrom|adminuser|login)=[^\s,.;]+", r"\1=<removed>", msg, flags=re.I)
    msg = re.sub(r"/adom/[^/\s]+", "/adom/<adom>", msg)
    msg = re.sub(r"\b\d{1,3}(?:\.\d{1,3}){3}\b", "<ip>", msg)
    return re.sub(r"https?://[^\s'\">]+", "<url>", msg)[:300]


def host_of(row: dict) -> str:
    for f in HOST_FIELDS:
        v = row.get(f)
        if v:
            return str(v).lower().rstrip(".")
    return str(row.get("dstip", "?"))


def url_prefix(row: dict) -> str:
    """For URL-list (Games CDNs) hits: host plus the first two path segments,
    enough to identify the CDN owner/package without query strings."""
    url = str(row.get("url", ""))
    rest = url.split("://", 1)[-1].split("?", 1)[0]
    parts = rest.split("/")
    return "/".join(parts[:3])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--check", action="store_true", help="test connection with one small query")
    ap.add_argument("--start", help='fixed window start, "YYYY-MM-DD HH:MM:SS" (with --end; for validation or a re-run)')
    ap.add_argument("--end", help="fixed window end, same format")
    args = ap.parse_args()
    cfg = load_config(args.config)
    faz = FAZ(cfg)

    end = dt.datetime.now()
    start = end - dt.timedelta(hours=cfg["hours"] if not args.check else 1)
    fmt = "%Y-%m-%d %H:%M:%S"
    s, e = start.strftime(fmt), end.strftime(fmt)
    if args.start and args.end:
        s, e = args.start, args.end
    limit = cfg["max_rows_per_query"] if not args.check else 200

    # One search per signal. Filters come from the config so they can be
    # corrected without editing code (category numbers differ per district).
    out = {"schema": SCHEMA, "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
           "window": {"start": s, "end": e, "tz": "FortiAnalyzer local time"},
           "site": cfg.get("site_label", ""), "feeds": {}, "unrated": None, "errors": []}
    for q in cfg["queries"]:
        name, kind = q["name"], q.get("key", "host")
        t = Tally()
        try:
            for row in faz.search(q["logtype"], q["filter"], s, e, limit):
                t.add(row, url_prefix(row) if kind == "url" else host_of(row))
        except Exception as ex:  # noqa: BLE001  keep going; the review reports it
            out["errors"].append(f"{name}: {scrub(str(ex))}")
        summ = t.summary(cfg["top_n"])
        if name == "unrated":
            out["unrated"] = summ
        else:
            out["feeds"][name] = summ
        print(f"{name}: {summ['blocks']} rows, {summ['devices']} devices, {summ['hosts']} hosts",
              file=sys.stderr)

    if args.check:
        print(json.dumps({k: {"blocks": v["blocks"], "devices": v["devices"]}
                          for k, v in out["feeds"].items()}, indent=1))
        print("errors:", out["errors"] or "none")
        return 0 if not out["errors"] else 1
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(out, indent=1) + "\n")
    else:
        print(json.dumps(out, indent=1))
    return 0 if not out["errors"] else 2


if __name__ == "__main__":
    sys.exit(main())
