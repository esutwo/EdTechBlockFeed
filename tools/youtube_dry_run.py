#!/usr/bin/env python3
"""Run the YouTube discovery source on its own and print what it finds.
Writes nothing: no state, no feed. For testing the source, the API key and
candidate queries.

    YOUTUBE_API_KEY=... python3 tools/youtube_dry_run.py [--queries N] [--query "text" ...]

  --queries N        only the first N configured daily queries (0 = all)
  --query "text"     test these queries instead of the configured ones
                     (repeatable; or TEST_QUERIES="a|b|c" in the environment)
  --with-state       start from data/state.json if present (followed channels,
                     re-reads); the default is an empty state, searches only
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import json
import os
import sys
import tomllib
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "collector"))

import youtube  # noqa: E402
from collect import http_get, log  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--queries", type=int, default=0, help="only the first N queries (0 = all)")
    ap.add_argument("--query", action="append", default=[], help="test this query (repeatable)")
    ap.add_argument("--with-state", action="store_true", help="start from data/state.json")
    args = ap.parse_args()
    cfg = tomllib.load(open(ROOT / "config" / "sources.toml", "rb"))
    y = cfg["youtube"]
    test = args.query + [q.strip() for q in os.environ.get("TEST_QUERIES", "").split("|") if q.strip()]
    if test:
        y["queries"], y["rotating_queries"], y["relevance_queries"] = test, [], []
        print(f"note: each search uses one of the API's 100 search calls a day, shared with the live collector")
    elif args.queries:
        y["queries"] = y["queries"][: args.queries]
    state: dict = {}
    sp = ROOT / "data" / "state.json"
    if args.with_state and sp.exists():
        full = json.loads(sp.read_text())
        state = {k: v for k, v in full.items() if k.startswith("youtube_")}
        state.pop("youtube_last", None)
        state.pop("youtube_search_last", None)
    watch = youtube.load_watch(ROOT / "seeds" / "youtube-watch.txt")
    metrics: collections.Counter = collections.Counter()
    links = youtube.discover(cfg, state, http_get, log, metrics, watch)
    by_host: dict[str, set[str]] = collections.defaultdict(set)
    for url, src in links:
        host = (urllib.parse.urlsplit(url).hostname or "").lower()
        by_host[host].add(src.split(":", 1)[1])
    print("\n== metrics ==")
    for k, v in sorted(metrics.items()):
        print(f"{k:36} {v}")
    print("\n== per query: videos returned / new / relevant / links ==")
    for q, s in sorted(state.get("youtube_queries", {}).items(), key=lambda kv: (-kv[1].get("new", 0), kv[0])):
        if s.get("last_run") == dt.date.today().isoformat() or s.get("runs"):
            print(f"{s.get('videos', 0):4} {s.get('new', 0):4} {s.get('relevant', 0):4} {s.get('links', 0):4}  [{s.get('kind', '')}] {q}")
    ch_min = int(y.get("channel_min_videos", 2))
    chans = {c: r for c, r in state.get("youtube_channels", {}).items() if r.get("n", 0) >= ch_min}
    print(f"\n== {len(chans)} channels with {ch_min}+ relevant videos (would be followed) ==")
    for c, r in sorted(chans.items(), key=lambda kv: -kv[1]["n"])[:40]:
        print(f"{r['n']:3}  {c}  {r.get('t', '')}")
    print("\n== suggested queries (title phrases not covered by a query) ==")
    for p, n in youtube.suggested_queries(cfg, state, dt.date.today()):
        print(f"{n:3}  {p}")
    if state.get("youtube_removed"):
        print("\n== removed videos ==")
        for r in state["youtube_removed"]:
            print(f"{r.get('id')}  {r.get('t', '')}")
    print(f"\n== {len(by_host)} distinct hosts from {len(links)} links ==")
    for host, vids in sorted(by_host.items(), key=lambda kv: -len(kv[1])):
        print(f"{len(vids):3}  {host}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
