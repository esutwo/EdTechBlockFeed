"""YouTube discovery: links to bypass sites posted in video descriptions and
comments.

Videos titled "new unblocked proxy 2026 working" are how most links reach
students; the sites are in the description or pinned in the comments, and
they are often lightly obfuscated ("site [dot] com", "gooqle") to get past
filters that scan text. This module searches YouTube for a configured set of
queries, reads the matching videos' descriptions and top comments, and
returns the links it finds. Every link still has to pass the normal filter
chain and live fingerprint in collect.py.

Needs the YouTube Data API v3 with an API key in YOUTUBE_API_KEY. Quota
(free tier 10,000 units/day): search.list costs 100 units per page,
videos.list and commentThreads.list cost 1 per call. A daily sweep of 30
queries with comments is roughly 3,500 units.

Standard library only.
"""
from __future__ import annotations

import datetime as dt
import gzip
import json
import os
import re
import urllib.error
import urllib.parse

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
# gaming-channel vlog costs no further quota.
RELEVANT_RE = re.compile(
    r"unblock|proxy|proxies|bypass|chromebook|school|goguardian|securly|lightspeed|"
    r"linewize|blocked|filter|ubg|unblok|games? (?:at|in|for) school", re.I)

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
# suffix, so ordinary prose ("e.g. the") is not read as a hostname.
_TLDS = ("com", "net", "org", "io", "dev", "app", "xyz", "site", "online", "live", "fun",
         "games", "gg", "lol", "wtf", "club", "me", "co", "us", "uk", "ca", "tv", "cc",
         "link", "page", "pages", "run", "sh", "ink", "men", "cfd", "sbs", "icu", "top",
         "space", "world", "life", "zone", "pro", "info", "biz", "cloud", "host", "tech",
         "it", "de", "fr", "nl", "eu", "ru", "kg", "ml", "ga", "tk", "cf", "gq")
BARE_RE = re.compile(
    r"(?<![\w@/.-])((?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+(?:" + "|".join(_TLDS) + r"))"
    r"(/[^\s\"'<>()\[\]{}`\\|^]*)?(?![\w-])", re.I)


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


def _call(http_get, endpoint: str, params: dict, key: str, log, metrics: dict, cost: int):
    params = dict(params, key=key)
    url = API + endpoint + "?" + urllib.parse.urlencode(params)
    metrics["youtube_quota_units"] += cost
    try:
        data, _ = http_get(url, timeout=30, headers={"Accept": "application/json"})
    except urllib.error.HTTPError as e:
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
        log(f"[youtube] {endpoint}: HTTP {e.code} {reason or body[:120]}")
        return None
    except Exception as e:  # noqa: BLE001
        log(f"[youtube] {endpoint}: {e}")
        return None
    try:
        return json.loads(data)
    except ValueError:
        return None


class QuotaExceeded(Exception):
    pass


def discover(cfg: dict, state: dict, http_get, log, metrics: dict) -> list[tuple[str, str]]:
    """Return [(url, source)] for links found in relevant videos. `source` is
    'youtube:<videoId>'. Updates state['youtube_last'] and
    state['youtube_videos'] (videoId -> date seen, pruned after 30 days)."""
    y = cfg.get("youtube", {})
    if not y.get("enabled"):
        return []
    key = os.environ.get("YOUTUBE_API_KEY")
    if not key:
        log("[youtube] YOUTUBE_API_KEY not set; skipped")
        metrics["youtube_no_key"] += 1
        return []
    now = dt.datetime.now(dt.timezone.utc)
    last = state.get("youtube_last")
    if last:
        age_h = (now - dt.datetime.fromisoformat(last)).total_seconds() / 3600
        if age_h < y.get("interval_hours", 24):
            log(f"[youtube] skipped (last run {age_h:.1f}h ago)")
            return []

    seen_videos: dict[str, str] = state.setdefault("youtube_videos", {})
    cutoff = (now - dt.timedelta(days=30)).date().isoformat()
    for vid in [v for v, d in seen_videos.items() if d < cutoff]:
        del seen_videos[vid]

    published_after = (now - dt.timedelta(days=y.get("published_within_days", 7))).strftime("%Y-%m-%dT%H:%M:%SZ")
    per_query = min(50, int(y.get("max_videos_per_query", 50)))
    want_comments = bool(y.get("comments", True))
    max_comments = min(100, int(y.get("max_comments_per_video", 20)))
    max_links = int(y.get("max_links_per_video", 15))
    budget = int(y.get("quota_budget", 4000))

    new_ids: list[str] = []
    links: list[tuple[str, str]] = []
    try:
        for q in y.get("queries", []):
            if metrics["youtube_quota_units"] + 100 > budget:
                log(f"[youtube] quota budget {budget} reached; stopping searches")
                break
            res = _call(http_get, "search", {
                "part": "id", "type": "video", "order": "date", "maxResults": per_query,
                "publishedAfter": published_after, "q": q, "safeSearch": "none",
            }, key, log, metrics, cost=100)
            metrics["youtube_searches"] += 1
            if not res:
                continue
            ids = [it["id"]["videoId"] for it in res.get("items", []) if it.get("id", {}).get("videoId")]
            fresh = [i for i in ids if i not in seen_videos and i not in new_ids]
            new_ids.extend(fresh)
            log(f"[youtube] {q!r}: {len(ids)} videos, {len(fresh)} new")

        relevant = 0
        for i in range(0, len(new_ids), 50):
            chunk = new_ids[i:i + 50]
            res = _call(http_get, "videos", {"part": "snippet", "id": ",".join(chunk), "maxResults": 50},
                        key, log, metrics, cost=1)
            if not res:
                continue
            for it in res.get("items", []):
                vid = it.get("id")
                sn = it.get("snippet", {})
                seen_videos[vid] = now.date().isoformat()
                metrics["youtube_videos_examined"] += 1
                text = (sn.get("title", "") + "\n" + sn.get("description", ""))
                if not RELEVANT_RE.search(text):
                    continue
                relevant += 1
                if want_comments and metrics["youtube_quota_units"] < budget:
                    cres = _call(http_get, "commentThreads", {
                        "part": "snippet", "videoId": vid, "maxResults": max_comments,
                        "order": "relevance", "textFormat": "plainText",
                    }, key, log, metrics, cost=1)
                    if cres:
                        metrics["youtube_comment_pages"] += 1
                        for c in cres.get("items", []):
                            top = c.get("snippet", {}).get("topLevelComment", {}).get("snippet", {})
                            text += "\n" + top.get("textDisplay", "")
                n = 0
                for u in extract_links(text):
                    if _skip(u):
                        continue
                    links.append((u, f"youtube:{vid}"))
                    n += 1
                    if n >= max_links:
                        break
                metrics["youtube_links_harvested"] += n
        metrics["youtube_videos_relevant"] += relevant
    except QuotaExceeded as e:
        log(f"[youtube] daily quota exhausted: {str(e)[:100]}")
        metrics["youtube_quota_exhausted"] += 1
    state["youtube_last"] = now.isoformat(timespec="seconds")
    log(f"[youtube] {len(new_ids)} new videos, {metrics['youtube_videos_relevant']} relevant, "
        f"{len(links)} links, ~{metrics['youtube_quota_units']} quota units")
    return links
