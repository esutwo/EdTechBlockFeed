#!/usr/bin/env python3
"""Probe one reported URL the way the collector would, and print what it saw:
HTTP status, title, the fingerprint verdict and evidence, scripts loaded,
service-worker registration, and for an S3-style bucket URL the bucket's
object listing. Writes nothing.

    python3 tools/probe_url.py https://s3.amazonaws.com/bucket/index.html
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "collector"))

import fingerprint  # noqa: E402
from collect import http_get  # noqa: E402

UA = "Mozilla/5.0 (X11; CrOS x86_64 14541.0.0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
BUCKET_RE = re.compile(r"^https?://(?:s3(?:[.-][a-z0-9-]+)?\.amazonaws\.com/([^/?#]+)|([^/]+)\.s3(?:[.-][a-z0-9-]+)?\.amazonaws\.com)")


def fetch(url: str, max_bytes: int = 2_000_000) -> tuple[str, str]:
    try:
        data, final = http_get(url, timeout=25, headers={"User-Agent": UA, "Accept": "*/*"}, max_bytes=max_bytes)
        return data.decode("utf-8", "replace"), final or url
    except Exception as e:  # noqa: BLE001
        return f"<<fetch failed: {type(e).__name__}: {str(e)[:120]}>>", url


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    url = sys.argv[1].strip()
    if not url.startswith("http"):
        url = "https://" + url
    print(f"== {url}")
    r = fingerprint.classify(url, timeout=25, ua=UA, cdn=True)
    print(f"verdict : {r.verdict}")
    print(f"evidence: {r.evidence}")
    print(f"final   : {r.final_url}")
    print(f"title   : {r.title!r}  size={r.size}  sw={r.sw}  hash={r.page_hash}")
    for s in (r.scripts or [])[:40]:
        print(f"script  : {s}")
    body, final = fetch(url)
    print(f"\n== first 2500 chars of {final}\n{body[:2500]}")
    # Inline script / sw / known-framework references
    for pat in (r"serviceWorker\.register\([^)]*\)", r"__uv\$config", r"scramjet", r"baremux|bare-mux", r"epoxy", r"wisp", r"rammerhead",
                r"about:blank", r"panic", r"cloak", r"discord\.gg/[A-Za-z0-9]+", r"https?://[^\s\"'<>]+"):
        hits = sorted(set(m.group(0) for m in re.finditer(pat, body, re.I)))
        if hits:
            print(f"\n[{pat}] {len(hits)} hit(s): " + ", ".join(hits[:25]))
    m = BUCKET_RE.match(url)
    if m:
        bucket = m.group(1) or m.group(2)
        listing, _ = fetch(f"https://s3.amazonaws.com/{bucket}/?list-type=2&max-keys=200", max_bytes=5_000_000)
        keys = re.findall(r"<Key>([^<]+)</Key>", listing)
        print(f"\n== bucket '{bucket}': {len(keys)} object(s) listed" + ("" if keys else f"\n{listing[:400]}"))
        for k in keys[:200]:
            print("  ", k)
    return 0


if __name__ == "__main__":
    sys.exit(main())
