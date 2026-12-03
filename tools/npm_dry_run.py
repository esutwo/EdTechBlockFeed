#!/usr/bin/env python3
"""Run the npm registry watcher on its own and print what it finds. Writes
nothing: no state, no feed. Uses the collector's saved state (data/state.json)
read-only for the learned vocabulary and maintainer expansion if present.

    python3 tools/npm_dry_run.py
"""
from __future__ import annotations

import collections
import json
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "collector"))

import npmwatch  # noqa: E402
from collect import http_get, log  # noqa: E402


def main() -> int:
    cfg = tomllib.load(open(ROOT / "config" / "sources.toml", "rb"))
    state_file = ROOT / "data" / "state.json"
    state = json.load(open(state_file)) if state_file.exists() else {}
    state = {"entries": state.get("entries", {})}  # read-only use; no cursor so the feed is probed fresh
    metrics: collections.Counter = collections.Counter()
    print("learned words:", npmwatch.learned_words(state))
    # Two passes: the first initialises the changes-feed cursor, the second reads from it.
    npmwatch.discover(cfg, state, http_get, log, metrics)
    state["npm_last"] = None
    out = npmwatch.discover(cfg, state, http_get, log, metrics)
    print("\n== metrics ==")
    for k, v in sorted(metrics.items()):
        print(f"{k:32} {v}")
    print(f"\n== {len(out)} candidates ==")
    for url, src in out:
        print(f"{src:50} {url}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
