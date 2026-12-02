#!/usr/bin/env python3
"""Run the YouTube discovery source on its own and print what it finds.
Writes nothing: no state, no feed. For testing the source and the API key.

    YOUTUBE_API_KEY=... python3 tools/youtube_dry_run.py [--queries N]
"""
from __future__ import annotations

import argparse
import collections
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
    args = ap.parse_args()
    cfg = tomllib.load(open(ROOT / "config" / "sources.toml", "rb"))
    if args.queries:
        cfg["youtube"]["queries"] = cfg["youtube"]["queries"][: args.queries]
    metrics: collections.Counter = collections.Counter()
    links = youtube.discover(cfg, {}, http_get, log, metrics)
    by_host: dict[str, set[str]] = collections.defaultdict(set)
    for url, src in links:
        host = (urllib.parse.urlsplit(url).hostname or "").lower()
        by_host[host].add(src.split(":", 1)[1])
    print("\n== metrics ==")
    for k, v in sorted(metrics.items()):
        print(f"{k:32} {v}")
    print(f"\n== {len(by_host)} distinct hosts from {len(links)} links ==")
    for host, vids in sorted(by_host.items(), key=lambda kv: -len(kv[1])):
        print(f"{len(vids):3}  {host}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
