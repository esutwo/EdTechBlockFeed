"""YouTube discovery: links to bypass sites posted in video descriptions and
comments.

Videos titled "new unblocked websites for school 2026" are how most links
reach students; the sites are in the description or pinned in the comments,
and they are often lightly obfuscated ("site [dot] com", "gooqle") to get past
filters that scan text. Every link found here still has to pass the normal
filter chain and live fingerprint in collect.py.

Videos are found four ways, cheapest first:

  watch list   seeds/youtube-watch.txt: videos and channels a person reported.
  channels     upload lists of channels that have already posted relevant
               videos (1 quota unit per channel; searches are limited to 100 a day).
  re-reads     videos from the last few days are read again, because the link
               is often pinned in a comment or added to the description after
               upload. A video that has disappeared since is recorded.
  searches     the configured queries, twice a day: a core set, a
               rotating set of low-yield queries, and a few relevance-ordered
               searches (what a student typing the query actually sees).

Needs the YouTube Data API v3 with an API key in YOUTUBE_API_KEY. Quota (free
tier): search.list has its own allowance of 100 calls a day; videos.list,
commentThreads.list, playlistItems.list and channels.list cost 1 unit per call
against 10,000 units a day.

Standard library only.
"""
from __future__ import annotations

import datetime as dt
import gzip
import json
import os
import re
import time
import urllib.error
import urllib.parse
from pathlib import Path

from hostutil import URL_RE

API = "https://www.googleapis.com/youtube/v3/"

# Hosts that appear in nearly every description and are never the point.
SKIP_HOSTS = (
    "youtube.com", "youtu.be", "youtube.googleapis.com", "google.com", "goo.gl",
    "discord.gg", "discord.com", "discordapp.com", "instagram.com", "tiktok.com",
    "twitter.com", "x.com", "facebook.com", "twitch.tv", "linktr.ee", "beacons.ai",
    "patreon.com", "ko-fi.com", "buymeacoffee.com", "paypal.me", "paypal.com",
    "cash.app", "venmo.com", "reddit.com", "snapchat.com", "t.me", "telegram.me",
    "amzn.to", "amazon.com", "spotify.com", "apple.com", "bit.ly",
)

# Words in a title or description that make a video relevant to the feed.
# Videos without one are skipped, so a query like "unblocked" that returns a
# gaming-channel vlog costs no further quota. Includes the misspellings
# uploaders use to get past moderation ("ublocked", "unblcked", "unbl0cked",
# "unbIocked" with a capital i).
RELEVANT_RE = re.compile(
    r"un-?b[l1i|][o0]ck|unblcked|unbloked|ublock|proxy|proxies|bypass|chromebook|school|goguardian|"
    r"securly|lightspeed|linewize|blocked|filter|ubg|unblok|games? (?:at|in|for) school", re.I)

# De-obfuscation of the common tricks before URL extraction.
_DOT = r"(?:\s*(?:\[\s*dot\s*\]|\(\s*dot\s*\)|\{\s*dot\s*\}|\[\s*\.\s*\]|\(\s*\.\s*\)|\s+dot\s+)\s*)"
_DEOBF = [
    (re.compile(r"hxxps?://", re.I), "https://"),
    (re.compile(r"h\*\*ps?://", re.I), "https://"),
    (re.compile(r"https?\s*:\s*/\s*/", re.I), "https://"),
    (re.compile(_DOT, re.I), "."),
    (re.compile(r"\[\s*:\s*\]|\(\s*:\s*\)"), ":"),
    (re.compile(r"\[\s*/\s*\]|\(\s*/\s*\)"), "/"),
]

# Bare domains without a scheme ("link: coolmath.pages.dev"). Kept narrow:
# at least two labels and a TLD from this list, or a known free-hosting
# suffix, so ordinary prose ("e.g. the") is not read as a hostname. Endings
# that are also common English words ("in", "is", "to") are left out.
_TLDS = ("com", "net", "org", "io", "dev", "app", "xyz", "site", "online", "live", "fun",
         "games", "gg", "lol", "wtf", "club", "me", "co", "us", "uk", "ca", "tv", "cc",
         "link", "page", "pages", "run", "sh", "ink", "men", "cfd", "sbs", "icu", "top",
         "space", "world", "life", "zone", "pro", "info", "biz", "cloud", "host", "tech",
         "it", "de", "fr", "nl", "eu", "ru", "kg", "ml", "ga", "tk", "cf", "gq",
         # 2026-12: endings seen on bypass sites in firewall logs and reviews
         "su", "baby", "asia", "africa", "best", "school", "academy", "study", "education",
         "wiki", "art", "lat", "cv", "mom", "bond", "cyou", "click", "quest", "rest",
         "shop", "store", "ws", "ai", "pw", "vip", "monster", "cam", "today", "ninja",
         "rocks", "works", "tools", "digital", "network", "website", "homes", "lat", "edu")
BARE_RE = re.compile(
    r"(?<![\w@/.-])((?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+(?:" + "|".join(sorted(set(_TLDS))) + r"))"
    r"(/[^\s\"'<>()\[\]{}`\\|^]*)?(?![\w-])", re.I)

_VIDEO_ID = r"[A-Za-z0-9_-]{11}"
_CHANNEL_ID = r"UC[A-Za-z0-9_-]{22}"
_STOP = {"the", "a", "an", "to", "for", "in", "on", "at", "of", "and", "or", "how", "is", "your",
         "my", "with", "this", "that", "you", "it", "i", "are", "no", "not", "any", "all", "get"}


def deobfuscate(text: str) -> str:
    for rx, rep in _DEOBF:
        text = rx.sub(rep, text)
    return text


def extract_links(text: str) -> list[str]:
    """URLs (with scheme) plus bare domains, de-obfuscated, de-duplicated."""
    text = deobfuscate(text)
    out: list[str] = []
    seen: set[str] = set()
    for m in URL_RE.findall(text):
        u = m.rstrip(".,;:!*_~'\")]>")
        if u.lower() not in seen:
            seen.add(u.lower())
            out.append(u)
    # Remove the scheme'd URLs before looking for bare domains so a URL's host
    # is not counted twice.
    stripped = URL_RE.sub(" ", text)
    for host, path in BARE_RE.findall(stripped):
        u = "https://" + host + (path or "")
        if u.lower() not in seen:
            seen.add(u.lower())
            out.append(u)
    return out


def _skip(url: str) -> bool:
    try:
        host = (urllib.parse.urlsplit(url).hostname or "").lower()
    except ValueError:
        return True
    return not host or any(host == s or host.endswith("." + s) for s in SKIP_HOSTS)


def load_watch(path: Path) -> dict:
    """Parse seeds/youtube-watch.txt: one video or channel per line, '#'
    comments allowed. Accepts a video URL or 11-character id, a channel URL or
    UC... id, or an @handle. Case is preserved (ids are case-sensitive)."""
    out = {"videos": [], "channels": [], "handles": []}
    if not path or not Path(path).exists():
        return out
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        s = line.split("#", 1)[0].strip()
        if not s:
            continue
        m = re.search(r"(?:^|/channel/)(" + _CHANNEL_ID + r")(?![\w-])", s)
        if m:
            out["channels"].append(m.group(1))
            continue
        m = re.search(r"(?:^|youtube\.com/)(@[\w.-]{3,30})(?![\w.-])", s)
        if m:
            out["handles"].append(m.group(1).lower())
            continue
        m = (re.search(r"(?:[?&]v=|youtu\.be/|/shorts/|/live/|/embed/)(" + _VIDEO_ID + r")(?![\w-])", s)
             or re.fullmatch("(" + _VIDEO_ID + ")", s))
        if m:
            out["videos"].append(m.group(1))
    return out


def expand_queries(queries: list[str], today: dt.date) -> list[str]:
    """Fill the {year} placeholder so "unblocked games {year}" never goes stale."""
    out = []
    for q in queries:
        q = q.replace("{year}", str(today.year)).strip()
        if q and q not in out:
            out.append(q)
    return out


def title_phrases(title: str, year: int) -> set[str]:
    """2- to 4-word phrases from a video title that could serve as a search
    query: must contain a bypass word and not start or end with a filler word.
    The current year is replaced by {year} so a phrase stays usable."""
    words = [("{year}" if w == str(year) else w) for w in re.findall(r"[a-z0-9']+", title.lower())]
    out = set()
    for n in (2, 3, 4):
        for i in range(len(words) - n + 1):
            p = words[i:i + n]
            if p[0] in _STOP or p[-1] in _STOP or len(set(p)) < n:
                continue
            s = " ".join(p)
            if RELEVANT_RE.search(s):
                out.add(s)
    return out


class QuotaExceeded(Exception):
    pass


# Quota (since June 2026): searches have their own allowance of 100 calls a day;
# every other call draws on 10,000 units a day. Both reset at midnight Pacific.
# A refused search (HTTP 429) means the day's searches are used up.
_sleep = time.sleep  # replaced in tests


def _pacific_day(now: dt.datetime) -> str:
    try:
        from zoneinfo import ZoneInfo
        return now.astimezone(ZoneInfo("America/Los_Angeles")).date().isoformat()
    except Exception:  # noqa: BLE001  (no tz database: standard-time offset is close enough)
        return (now - dt.timedelta(hours=8)).date().isoformat()


def _call(http_get, endpoint: str, params: dict, key: str, log, metrics: dict, cost: int):
    params = dict(params, key=key)
    url = API + endpoint + "?" + urllib.parse.urlencode(params)
    metrics["youtube_quota_units"] += cost
    err = None
    try:
        data, _ = http_get(url, timeout=30, headers={"Accept": "application/json"})
    except urllib.error.HTTPError as e:
        err = e
    except Exception as e:  # noqa: BLE001
        log(f"[youtube] {endpoint}: {e}")
        return None
    if err is not None:
        e = err
        body = ""
        try:
            raw = e.read()
            if (e.headers.get("Content-Encoding") or "").lower() == "gzip" or raw[:2] == b"\x1f\x8b":
                raw = gzip.decompress(raw)
            body = raw.decode("utf-8", "replace")[:300]
        except Exception:  # noqa: BLE001
            pass
        reason = ""
        try:
            reason = json.loads(body)["error"]["errors"][0]["reason"]
        except Exception:  # noqa: BLE001
            pass
        if e.code == 403 and ("quota" in body.lower() or reason == "quotaExceeded"):
            raise QuotaExceeded(reason or body) from e
        if endpoint == "commentThreads" and e.code in (403, 404):
            # commentsDisabled / videoNotFound: routine, not worth a log line each
            metrics["youtube_comments_unavailable"] += 1
            return None
        if endpoint == "playlistItems" and e.code == 404:
            # channel deleted or has no public uploads
            metrics["youtube_channels_unavailable"] += 1
            return None
        if e.code == 429:
            metrics["youtube_rate_limited"] += 1
        log(f"[youtube] {endpoint}: HTTP {e.code} {reason or body[:200]}")
        return None
    try:
        return json.loads(data)
    except ValueError:
        return None


def _hours_since(iso: str | None, now: dt.datetime) -> float:
    if not iso:
        return 1e9
    try:
        return (now - dt.datetime.fromisoformat(iso)).total_seconds() / 3600
    except ValueError:
        return 1e9


def _host(url: str) -> str:
    try:
        return (urllib.parse.urlsplit(url).hostname or "").lower()
    except ValueError:
        return ""


def discover(cfg: dict, state: dict, http_get, log, metrics: dict,
             watch: dict | None = None) -> list[tuple[str, str]]:
    """Return [(url, source)] for links found in relevant videos. `source` is
    'youtube:<videoId>'. Keeps its working data in state under youtube_*:
    videos seen (30 days), channels that posted relevant videos, per-query
    yield, title phrases, and videos that were removed."""
    y = cfg.get("youtube", {})
    if not y.get("enabled"):
        return []
    key = os.environ.get("YOUTUBE_API_KEY")
    if not key:
        log("[youtube] YOUTUBE_API_KEY not set; skipped")
        metrics["youtube_no_key"] += 1
        return []
    now = dt.datetime.now(dt.timezone.utc)
    today = now.date().isoformat()
    if _hours_since(state.get("youtube_last"), now) < y.get("interval_hours", 8):
        log(f"[youtube] skipped (last sweep {_hours_since(state.get('youtube_last'), now):.1f}h ago)")
        return []
    watch = watch or {"videos": [], "channels": [], "handles": []}

    # --- state -------------------------------------------------------------
    videos: dict[str, dict] = state.setdefault("youtube_videos", {})
    for vid, rec in list(videos.items()):
        if isinstance(rec, str):               # pre-overhaul format: videoId -> date
            videos[vid] = rec = {"d": rec}
    cutoff = (now - dt.timedelta(days=30)).date().isoformat()
    for vid in [v for v, r in videos.items() if r.get("d", "") < cutoff]:
        del videos[vid]
    channels: dict[str, dict] = state.setdefault("youtube_channels", {})
    ch_cutoff = (now - dt.timedelta(days=int(y.get("channel_days", 45)))).date().isoformat()
    for ch in [c for c, r in channels.items() if r.get("last", "") < ch_cutoff]:
        del channels[ch]
    qstats: dict[str, dict] = state.setdefault("youtube_queries", {})
    phrases: dict[str, int] = state.setdefault("youtube_phrases", {})
    removed: list[dict] = state.setdefault("youtube_removed", [])
    handles: dict[str, str] = state.setdefault("youtube_handles", {})

    per_query = min(50, int(y.get("max_videos_per_query", 50)))
    want_comments = bool(y.get("comments", True))
    max_comments = min(100, int(y.get("max_comments_per_video", 20)))
    max_links = int(y.get("max_links_per_video", 15))
    budget = int(y.get("quota_budget", 4500))

    def left(cost: int) -> bool:
        return metrics["youtube_quota_units"] + cost <= budget

    # Search calls made so far in the current Pacific day (the API's own day).
    pday = _pacific_day(now)
    sday = state.get("youtube_search_day") or {}
    if sday.get("day") != pday:
        sday = {"day": pday, "calls": 0}
    state["youtube_search_day"] = sday
    search_cap = int(y.get("search_calls_per_day", 90))

    # ids to read this sweep -> why ("watch", "channel", "recheck", or a query)
    todo: dict[str, str] = {}
    forced: set[str] = set()                   # skip the relevance gate
    links: list[tuple[str, str]] = []

    try:
        # --- 1. watch list (reported videos, channels, handles) -------------
        rc_cut = (now - dt.timedelta(days=int(y.get("recheck_days", 5)))).date().isoformat()
        rc_hours = y.get("recheck_interval_hours", 24)
        for vid in watch["videos"]:
            rec = videos.get(vid)
            if rec is None or (not rec.get("gone") and rec.get("d", "") >= rc_cut
                               and _hours_since(rec.get("rc"), now) >= rc_hours):
                todo.setdefault(vid, "watch")
            forced.add(vid)
        seeded_channels = set(watch["channels"])
        for h in watch["handles"]:
            if h not in handles and left(1):
                res = _call(http_get, "channels", {"part": "id", "forHandle": h}, key, log, metrics, cost=1)
                items = (res or {}).get("items") or []
                handles[h] = items[0]["id"] if items else ""
            if handles.get(h):
                seeded_channels.add(handles[h])

        # --- 2. searches (twice a day) --------------------------------------
        # A search that did not get an answer (daily allowance used up,
        # network) is kept in youtube_search_retry and tried again on a later
        # run, without waiting for the next search sweep.
        sweep = _hours_since(state.get("youtube_search_last"), now) >= y.get("search_interval_hours", 12)
        retry = [tuple(r) for r in state.get("youtube_search_retry", []) if len(r) == 3]
        if (sweep or retry) and sday["calls"] >= search_cap:
            log(f"[youtube] {sday['calls']} search calls already made today (cap {search_cap}); "
                f"searches wait for the next Pacific day")
            metrics["youtube_search_cap_reached"] += 1
        elif sweep or retry:
            core = expand_queries(y.get("queries", []), now.date())
            rotating = expand_queries(y.get("rotating_queries", []), now.date())
            n_rot = min(len(rotating), int(y.get("rotate_per_sweep", 3)))
            pos = int(state.get("youtube_rotate", 0)) % max(1, len(rotating))
            picked = [rotating[(pos + i) % len(rotating)] for i in range(n_rot)]
            if sweep:
                state["youtube_rotate"] = (pos + n_rot) % max(1, len(rotating))
            relevance = expand_queries(y.get("relevance_queries", []), now.date())
            plan = ([(q, "date", "core") for q in core] + [(q, "date", "rotating") for q in picked]
                    + [(q, "relevance", "relevance") for q in relevance])
            if sweep:
                # searches still owed from an earlier run go first, once each
                plan = retry + [p for p in plan if p not in retry]
            else:
                plan = retry
                log(f"[youtube] retrying {len(retry)} search(es) left from an earlier run")
            failed: list[tuple[str, str, str]] = []
            pause = float(y.get("search_pause_seconds", 2))
            after_date = (now - dt.timedelta(days=int(y.get("published_within_days", 7)))).strftime("%Y-%m-%dT%H:%M:%SZ")
            after_rel = (now - dt.timedelta(days=int(y.get("relevance_published_within_days", 30)))).strftime("%Y-%m-%dT%H:%M:%SZ")
            extra_pages = int(y.get("max_extra_pages", 5))
            page_min_new = int(y.get("paginate_min_new", 10))
            for n, (q, order, kind) in enumerate(plan):
                if sday["calls"] >= search_cap:
                    failed.extend(plan[n:])
                    log(f"[youtube] daily search cap {search_cap} reached; "
                        f"{len(plan) - n} search(es) left for a later run")
                    metrics["youtube_search_cap_reached"] += 1
                    break
                label = q if order == "date" else f"{q} [relevance]"
                st = qstats.setdefault(label, {"runs": 0, "videos": 0, "new": 0, "relevant": 0, "links": 0})
                st["kind"] = kind
                st["runs"] += 1
                st["last_run"] = today
                token, page, got, fresh_n = None, 0, 0, 0
                limited_before = metrics["youtube_rate_limited"]
                if metrics["youtube_searches"] and pause > 0:
                    _sleep(pause)
                while True:
                    params = {"part": "id", "type": "video", "order": order, "maxResults": per_query,
                              "publishedAfter": after_date if order == "date" else after_rel,
                              "q": q, "safeSearch": "none"}
                    if token:
                        params["pageToken"] = token
                    res = _call(http_get, "search", params, key, log, metrics, cost=0)
                    metrics["youtube_searches"] += 1
                    sday["calls"] += 1
                    if res is None:
                        if page == 0:
                            failed.append((q, order, kind))
                        break
                    ids = [it["id"]["videoId"] for it in res.get("items", []) if it.get("id", {}).get("videoId")]
                    fresh = [i for i in ids if i not in videos and i not in todo]
                    for i in fresh:
                        todo[i] = label
                    got += len(ids)
                    fresh_n += len(fresh)
                    token = res.get("nextPageToken")
                    page += 1
                    # A second page only when the first was full and mostly
                    # unseen: more new videos than one page can hold.
                    if not (token and page == 1 and len(ids) >= per_query and len(fresh) >= page_min_new
                            and extra_pages > 0 and sday["calls"] < search_cap):
                        break
                    extra_pages -= 1
                    metrics["youtube_search_extra_pages"] += 1
                if failed and failed[-1] == (q, order, kind):
                    st["runs"] -= 1  # no answer from the API: not a run with no results
                    log(f"[youtube] {label!r}: search failed; will retry next run")
                    if metrics["youtube_rate_limited"] > limited_before:
                        # Refused: the day's search allowance is gone (other
                        # users of the key, or dry runs). Stop until tomorrow.
                        sday["calls"] = max(sday["calls"], search_cap)
                        failed.extend(plan[n + 1:])
                        log(f"[youtube] search allowance used up; {len(plan) - n - 1} more search(es) left for a later run")
                        break
                    continue
                st["videos"] += got
                st["new"] += fresh_n
                if fresh_n:
                    st["last_new"] = today
                log(f"[youtube] {label!r}: {got} videos, {fresh_n} new")
            state["youtube_search_retry"] = [list(f) for f in failed]
            metrics["youtube_searches_failed"] += len(failed)
            if sweep:
                state["youtube_search_last"] = now.isoformat(timespec="seconds")

        # --- 3. uploads of channels already known to post bypass videos -----
        ch_min = int(y.get("channel_min_videos", 2))
        watched = sorted((c for c, r in channels.items() if r.get("n", 0) >= ch_min and c not in seeded_channels),
                         key=lambda c: channels[c].get("last", ""), reverse=True)
        watched = list(seeded_channels) + watched[: int(y.get("channel_max", 150))]
        for ch in watched:
            if not left(1):
                break
            res = _call(http_get, "playlistItems", {
                "part": "contentDetails", "playlistId": "UU" + ch[2:],
                "maxResults": int(y.get("channel_uploads", 10))}, key, log, metrics, cost=1)
            metrics["youtube_channels_checked"] += 1
            for it in (res or {}).get("items", []):
                vid = it.get("contentDetails", {}).get("videoId")
                if vid and vid not in videos and vid not in todo:
                    todo[vid] = "channel"
                    metrics["youtube_videos_from_channels"] += 1
                if vid and ch in seeded_channels:
                    forced.add(vid)

        # --- 4. re-read recent relevant videos (late links, removals) -------
        for vid, rec in videos.items():
            if (rec.get("rel") and not rec.get("gone") and rec.get("d", "") >= rc_cut
                    and _hours_since(rec.get("rc"), now) >= rc_hours and vid not in todo):
                todo[vid] = "recheck"

        # --- read the videos -------------------------------------------------
        ids = list(todo)
        for i in range(0, len(ids), 50):
            chunk = ids[i:i + 50]
            if not left(1):
                break
            res = _call(http_get, "videos", {"part": "snippet", "id": ",".join(chunk), "maxResults": 50},
                        key, log, metrics, cost=1)
            if res is None:
                continue
            got = {it.get("id"): it for it in res.get("items", [])}
            for vid in chunk:
                why = todo[vid]
                rec = videos.get(vid)
                it = got.get(vid)
                if it is None:
                    # Not returned: deleted, made private, or taken down.
                    if rec is not None and not rec.get("gone"):
                        rec["gone"] = today
                        removed.append({"id": vid, "d": today, "first": rec.get("d", ""),
                                        "ch": rec.get("ch", ""), "t": rec.get("t", ""),
                                        "hosts": rec.get("hosts", [])})
                        metrics["youtube_videos_removed"] += 1
                    elif rec is None and why == "watch":
                        videos[vid] = {"d": today, "gone": today, "t": "(reported; already removed)"}
                        removed.append({"id": vid, "d": today, "first": "", "ch": "", "t": "(reported; already removed)", "hosts": []})
                        metrics["youtube_videos_removed"] += 1
                    continue
                sn = it.get("snippet", {})
                first_time = rec is None
                if first_time:
                    rec = videos[vid] = {"d": today}
                    metrics["youtube_videos_examined"] += 1
                else:
                    metrics["youtube_videos_reread"] += 1
                ch = sn.get("channelId", "")
                title = sn.get("title", "")
                rec.update(ch=ch, t=title[:90], rc=now.isoformat(timespec="seconds"))
                desc_text = title + "\n" + sn.get("description", "")
                relevant = bool(RELEVANT_RE.search(desc_text)) or vid in forced
                if not relevant:
                    continue
                rec["rel"] = 1
                if first_time:
                    metrics["youtube_videos_relevant"] += 1
                    if why in qstats:
                        qstats[why]["relevant"] += 1
                    if ch:
                        c = channels.setdefault(ch, {"n": 0})
                        c["n"] += 1
                        c["last"] = today
                        c["t"] = sn.get("channelTitle", "")[:60]
                    for p in title_phrases(title, now.year):
                        phrases[p] = phrases.get(p, 0) + 1
                comment_text = ""
                if want_comments and left(1):
                    cres = _call(http_get, "commentThreads", {
                        "part": "snippet", "videoId": vid, "maxResults": max_comments,
                        "order": "relevance", "textFormat": "plainText",
                    }, key, log, metrics, cost=1)
                    if cres:
                        metrics["youtube_comment_pages"] += 1
                        for c in cres.get("items", []):
                            top = c.get("snippet", {}).get("topLevelComment", {}).get("snippet", {})
                            comment_text += "\n" + top.get("textDisplay", "")
                known = set(rec.get("hosts", []))
                desc_links = [u for u in extract_links(desc_text) if not _skip(u)]
                desc_hosts = {_host(u) for u in desc_links}
                com_links = [u for u in extract_links(comment_text) if not _skip(u) and _host(u) not in desc_hosts]
                n = 0
                for u, where in [(u, "description") for u in desc_links] + [(u, "comments") for u in com_links]:
                    if n >= max_links:
                        break
                    h = _host(u)
                    if h in known:
                        continue                      # already handed over on an earlier read
                    known.add(h)
                    links.append((u, f"youtube:{vid}"))
                    n += 1
                    metrics[f"youtube_links_from_{where}"] += 1
                    if not first_time:
                        metrics["youtube_links_added_later"] += 1
                rec["hosts"] = sorted(known)[:40]
                metrics["youtube_links_harvested"] += n
                if why in qstats:
                    qstats[why]["links"] += n
    except QuotaExceeded as e:
        log(f"[youtube] daily quota exhausted: {str(e)[:100]}")
        metrics["youtube_quota_exhausted"] += 1

    del removed[:-100]
    if len(phrases) > 1500:                           # keep the dictionary bounded
        for p, _n in sorted(phrases.items(), key=lambda kv: kv[1])[: len(phrases) - 1000]:
            del phrases[p]
    state["youtube_last"] = now.isoformat(timespec="seconds")
    metrics["youtube_search_calls_today"] = sday["calls"]
    metrics["youtube_channels_watched"] = len(watched)
    log(f"[youtube] {metrics['youtube_videos_examined']} new videos ({metrics['youtube_videos_relevant']} relevant), "
        f"{metrics['youtube_videos_reread']} re-read, {metrics['youtube_videos_removed']} removed, "
        f"{metrics['youtube_channels_checked']} channels, {len(links)} links, "
        f"~{metrics['youtube_quota_units']} quota units, "
        f"{sday['calls']} search calls today")
    return links


def suggested_queries(cfg: dict, state: dict, today: dt.date) -> list[tuple[str, int]]:
    """Title phrases seen on several relevant videos that no configured query
    already covers (every word of the phrase appears in one query)."""
    y = cfg.get("youtube", {})
    have = [set(q.replace("{year}", str(today.year)).lower().split())
            for q in y.get("queries", []) + y.get("rotating_queries", []) + y.get("relevance_queries", [])]
    need = int(y.get("suggest_min_videos", 4))
    out = []
    for p, n in state.get("youtube_phrases", {}).items():
        words = set(p.replace("{year}", str(today.year)).split())
        if n >= need and not any(words <= h for h in have):
            out.append((p, n))
    out.sort(key=lambda kv: (-kv[1], -len(kv[0].split()), kv[0]))
    # Drop a phrase when a longer one with the same count contains it.
    kept: list[tuple[str, int]] = []
    for p, n in out:
        if not any(n == kn and f" {p} " in f" {kp} " for kp, kn in kept):
            kept.append((p, n))
    return kept[: int(y.get("suggest_max", 25))]


def write_review(cfg: dict, state: dict, path: Path) -> None:
    """review/youtube.txt: what each query is finding, phrases worth adding as
    queries, channels being followed, and videos that were removed."""
    today = dt.date.today()
    lines = ["# YouTube source: query yield and tuning (informational, rewritten every run).",
             "# Edit the query lists in config/sources.toml -> [youtube]; report a video or",
             "# channel in seeds/youtube-watch.txt.",
             "#",
             "# Query yield since tracking began. A query with runs but no 'new' for weeks",
             "# belongs in rotating_queries (or can be removed).",
             "# query\tkind\truns\tvideos_returned\tnew_videos\trelevant\tlinks\tlast_new"]
    qs = state.get("youtube_queries", {})
    for q, s in sorted(qs.items(), key=lambda kv: (-kv[1].get("new", 0), kv[0])):
        lines.append("\t".join(str(x) for x in [q, s.get("kind", ""), s.get("runs", 0), s.get("videos", 0),
                                               s.get("new", 0), s.get("relevant", 0), s.get("links", 0),
                                               s.get("last_new", "-")]))
    lines += ["", "# Suggested queries: phrases from the titles of relevant videos that no",
              "# configured query covers. To use one, add it to queries in sources.toml.",
              "# phrase\tvideos"]
    for p, n in suggested_queries(cfg, state, today):
        lines.append(f"{p}\t{n}")
    ch_min = int(cfg.get("youtube", {}).get("channel_min_videos", 2))
    lines += ["", f"# Channels followed (posted {ch_min}+ relevant videos; uploads checked every sweep).",
              "# channel_id\trelevant_videos\tlast_seen\ttitle"]
    for c, r in sorted(state.get("youtube_channels", {}).items(), key=lambda kv: (-kv[1].get("n", 0), kv[0])):
        if r.get("n", 0) >= ch_min:
            lines.append("\t".join([c, str(r.get("n", 0)), r.get("last", ""), r.get("t", "")]))
    lines += ["", "# Videos removed after the collector read them (deleted, private or taken down).",
              "# Their links were already handed to the filters.",
              "# removed\tvideo_id\tfirst_seen\tchannel_id\ttitle\thosts"]
    for r in reversed(state.get("youtube_removed", [])[-50:]):
        lines.append("\t".join([r.get("d", ""), r.get("id", ""), r.get("first", ""), r.get("ch", ""),
                                r.get("t", ""), " ".join(r.get("hosts", []))]))
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")
