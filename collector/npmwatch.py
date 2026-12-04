"""npm registry watcher: proxy and games "sites" published as npm packages.

A package with an index.html or index.svg becomes a web page the moment it is
published, at cdn.jsdelivr.net/npm/<name>/index.html (and on unpkg, esm.sh,
...). No domain, no hosting account, nothing for a category filter to rate.
The collector already blocks such packages per package once a link to one is
seen somewhere; this module finds them at publish time instead, from three
directions:

1. The registry's live changes feed (replicate.npmjs.com/_changes): every
   publish, filtered by name against bypass words and the decoy vocabulary.
2. Registry search for the same words (catches packages whose description,
   not name, gives them away; also the backlog from before the feed cursor).
3. Maintainer expansion: every npm account behind a confirmed package gets
   all of its other packages checked. Decoy-named packages ("opiumbest",
   "career-plans") are found this way, since the same account publishes the
   next one.

A package that passes the name/description filter is triaged without
downloading its tarball: its packument says how many files it has and
whether it has dependencies (a static site has few files and none), and
jsDelivr's file-listing API says whether there is an index.html / index.svg /
service worker inside. The entry file is then handed to the normal
candidate pipeline as a cdn.jsdelivr.net URL, so the live fingerprint and the
per-package URL entries work exactly as for packages found through links.

The decoy vocabulary is learned: words that recur in the names of confirmed
packages and hosts ("classroom", "calculator", "study", ...) are added to
the name filter automatically and listed in latest-run.md, so the filter
keeps up with the naming fashion without a config edit.

Standard library only. No API key: the registry and jsDelivr APIs are public.
"""
from __future__ import annotations

import collections
import datetime as dt
import json
import re
import time
import urllib.error
import urllib.parse

REGISTRY = "https://registry.npmjs.org/"
REPLICATE = "https://replicate.npmjs.com/"
JSDELIVR_API = "https://data.jsdelivr.com/v1/packages/npm/"
CDN = "https://cdn.jsdelivr.net/npm/"

# Words that mark a bypass package by name or description, before any learning.
SEED_WORDS = [
    "unblocked", "unblock", "ubg", "proxy", "proxies", "bypass", "scramjet", "ultraviolet",
    "rammerhead", "interstellar", "eaglercraft", "gn-math", "gnmath", "classroom6x", "nowgg",
    "holyunblocker", "titaniumnetwork", "wisp", "baremux", "epoxy",
]
# Words that never count as evidence on their own, even if confirmed names
# share them (too common across the registry).
# Words that are evidence only together with a static-site shape: they are
# everywhere on the registry (game engines, casino widget libraries, ...).
GENERIC_WORDS = {"game", "games", "play", "gaming", "math", "maths", "science", "study", "school",
                 "class", "classroom", "learn", "learning", "quiz", "lesson", "edu", "education"}
STOP_WORDS = {
    "js", "lib", "core", "utils", "util", "plugin", "react", "vue", "node", "api", "cli",
    "test", "demo", "app", "web", "www", "html", "css", "svg", "index", "site", "page",
    "ui", "kit", "tools", "tool", "data", "types", "config", "dev", "the", "and", "for",
    "my", "new", "best", "free", "online", "com", "net", "org", "io", "main", "www",
    "pages", "github", "vercel", "netlify", "cloudflare", "static", "hosting", "east",
    "west", "north", "south", "central", "lax", "nyc", "sfo", "ams", "fra", "sgp",
    "update", "docs", "beta", "alpha", "star", "tech", "player", "hub", "wiki", "sys",
    "gif", "pixel", "alt", "home", "info", "help", "portal", "link", "links", "cdn",
}
# Files that mark a static site / proxy front end inside a package.
MARKER_RE = re.compile(
    r"(^|/)(index\.(html?|svg)|sw\.js|uv\.(bundle|config|sw|handler|client)\.js|"
    r"scramjet\.[a-z.]*js|bare-?mux[^/]*\.js|epoxy[^/]*\.js|wisp[^/]*\.js|"
    r"rammerhead[^/]*\.js|games?\.json|.*\.swf)$", re.I)
ENTRY_PREFERENCE = ("index.html", "index.svg", "index.htm")
# A page that only exists under one of these directories is a library's
# example or test fixture, not a site.
INCIDENTAL_DIR_RE = re.compile(r"(^|/)(tests?|__tests__|spec|specs|fixtures?|examples?|demos?|docs?|"
                               r"templates?|samples?|benchmarks?|coverage|storybook|\.storybook)/", re.I)


def _tokens(name: str) -> list[str]:
    name = name.split("/")[-1] if name.startswith("@") else name
    return [t for t in re.split(r"[^a-z0-9]+", name.lower()) if len(t) >= 3 and t not in STOP_WORDS]


def learned_words(state: dict, min_sources: int = 3, max_words: int = 40) -> list[str]:
    """Words that recur in the names of confirmed packages and confirmed
    discovered hosts across at least `min_sources` different domains or
    packages. Static sites get decoy names in waves ("classroom", "study",
    "calculator"); this picks the wave up from the collector's own
    confirmations, while a single operator's fleet of look-alike names
    (one apex, many hosts) teaches nothing."""
    where: dict[str, set[str]] = collections.defaultdict(set)
    for key, e in state.get("entries", {}).items():
        if e.get("status") != "confirmed":
            continue
        if e.get("kind") == "cdn" and e.get("cdn_kind") == "npm":
            pkg = e.get("owner", "")
            for t in set(_tokens(pkg)):
                where[t].add("npm:" + pkg)
        elif e.get("kind") == "host" and e.get("source", "").split(":")[0] not in ("list",):
            labels = key.split(".")
            if len(labels) >= 3:
                apex = ".".join(labels[-2:])
                for t in set(_tokens(labels[0])):
                    where[t].add(apex)
    ranked = sorted(((len(v), w) for w, v in where.items() if len(v) >= min_sources and len(w) >= 4
                     and not w.isdigit()), reverse=True)
    return [w for _, w in ranked[:max_words]]


def _name_hit(text: str, words: list[str]) -> str | None:
    """First word found in text. Short words (under 5 letters, e.g. 'ubg',
    'wisp') must stand on their own so 'ubg' does not match 'subgraph'."""
    t = text.lower()
    for w in words:
        if len(w) < 5:
            if re.search(r"(?<![a-z])" + re.escape(w) + r"(?![a-z])", t):
                return w
        elif w in t:
            return w
    return None


def _get_json(http_get, url: str, log, timeout: int = 30, headers: dict | None = None, attempts: int = 3):
    for attempt in range(attempts):
        try:
            data, _ = http_get(url, timeout=timeout, headers=headers or {"Accept": "application/json"})
            return json.loads(data)
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < attempts - 1:
                try:
                    wait = int(e.headers.get("Retry-After", "0"))
                except ValueError:
                    wait = 0
                time.sleep(max(wait, 5 * (attempt + 1)))
                continue
            if e.code not in (404,):
                log(f"[npm] {url.split('?')[0][:90]}: HTTP {e.code}")
            return None
        except Exception as e:  # noqa: BLE001
            log(f"[npm] {url.split('?')[0][:90]}: {str(e)[:80]}")
            return None
    return None


def _search_call(http_get, query: str, size: int, log):
    """registry search, spaced out: the registry rate-limits bursts (429)."""
    time.sleep(1.5)
    return _get_json(http_get, f"{REGISTRY}-/v1/search?" + urllib.parse.urlencode(
        {"text": query, "size": size}), log)


# --- the three discovery directions ----------------------------------------

def _changes(cfg: dict, state: dict, http_get, log, metrics: dict, words: list[str]) -> set[str]:
    """Package names from the live changes feed whose name matches a word."""
    n = cfg.get("npm", {})
    seq = state.get("npm_seq")
    if seq is None:
        info = _get_json(http_get, REPLICATE, log)
        if not info or "update_seq" not in info:
            log("[npm] changes feed unreachable; search and maintainer expansion only")
            metrics["npm_changes_unavailable"] += 1
            return set()
        state["npm_seq"] = info["update_seq"]  # start from now; no backfill
        log(f"[npm] changes feed cursor initialised at seq {info['update_seq']}")
        return set()
    found: set[str] = set()
    scanned = 0
    budget = int(n.get("max_changes_per_run", 20000))
    page = int(n.get("changes_page", 5000))
    while scanned < budget:
        q = urllib.parse.urlencode({"since": seq, "limit": page})
        res = _get_json(http_get, f"{REPLICATE}_changes?{q}", log, timeout=60)
        if not res or "results" not in res:
            metrics["npm_changes_unavailable"] += 1
            break
        rows = res["results"]
        if not rows:
            break
        for row in rows:
            name = row.get("id", "")
            if row.get("deleted") or not name or name.startswith("_design/"):
                continue
            if _name_hit(name, words):
                found.add(name)
        scanned += len(rows)
        seq = res.get("last_seq", rows[-1].get("seq", seq))
        if len(rows) < page:
            break
    state["npm_seq"] = seq
    metrics["npm_changes_scanned"] += scanned
    metrics["npm_changes_name_hits"] += len(found)
    log(f"[npm] changes feed: {scanned} publishes scanned, {len(found)} name hits")
    return found


def _search(cfg: dict, http_get, log, metrics: dict, words: list[str], seen: dict) -> set[str]:
    """Package names from registry search for the seed words and the learned
    words. New or recently updated packages only."""
    n = cfg.get("npm", {})
    days = int(n.get("search_recent_days", 14))
    cutoff = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)).strftime("%Y-%m-%dT")
    queries = list(n.get("search_queries", [])) + words[: int(n.get("search_learned_words", 15))]
    found: set[str] = set()
    for q in dict.fromkeys(queries):
        res = _search_call(http_get, q, int(n.get("search_size", 100)), log)
        metrics["npm_searches"] += 1
        if not res:
            continue
        for obj in res.get("objects", []):
            pkg = obj.get("package", {})
            name = pkg.get("name", "")
            date = pkg.get("date", "")
            if not name or name in seen:
                continue
            if date and date < cutoff and not _name_hit(name, words):
                continue  # old and only matched by description ranking
            found.add(name)
    metrics["npm_search_hits"] += len(found)
    return found


def _maintainers(cfg: dict, state: dict, http_get, log, metrics: dict) -> set[str]:
    """All packages of every npm account behind a confirmed package."""
    n = cfg.get("npm", {})
    expand_days = int(n.get("maintainer_expand_days", 1))
    per_run = int(n.get("maintainer_expand_max", 25))
    today = dt.date.today().isoformat()
    accounts: dict[str, dict] = state.setdefault("npm_maintainers", {})
    # Learn accounts from confirmed packages whose packument we have not read.
    confirmed = [e.get("owner") for e in state.get("entries", {}).values()
                 if e.get("status") == "confirmed" and e.get("kind") == "cdn" and e.get("cdn_kind") == "npm"]
    learned_from: set[str] = set(state.setdefault("npm_maintainers_read", []))
    for pkg in confirmed:
        if not pkg or pkg in learned_from:
            continue
        doc = _get_json(http_get, REGISTRY + urllib.parse.quote(pkg, safe="@"), log)
        learned_from.add(pkg)
        metrics["npm_packuments"] += 1
        for m in (doc or {}).get("maintainers", []) or []:
            user = (m.get("name") or m.get("username") or "").lower()
            if user:
                accounts.setdefault(user, {"from": pkg, "last_expanded": None, "packages": 0})
    state["npm_maintainers_read"] = sorted(learned_from)
    due = [u for u, a in accounts.items()
           if not a.get("last_expanded") or (dt.date.today() - dt.date.fromisoformat(a["last_expanded"])).days >= expand_days]
    found: set[str] = set()
    for user in due[:per_run]:
        res = _search_call(http_get, f"maintainer:{user}", 250, log)
        metrics["npm_searches"] += 1
        if res is None:
            continue
        names = [o.get("package", {}).get("name", "") for o in res.get("objects", [])]
        names = [x for x in names if x]
        total = int(res.get("total") or len(names))
        accounts[user].update({"last_expanded": today, "packages": total})
        if total > int(n.get("maintainer_max_packages", 100)):
            # A company account with hundreds of packages is not a student
            # operator; expanding it costs hundreds of lookups for nothing.
            accounts[user]["skipped"] = "too many packages"
            metrics["npm_maintainers_skipped_large"] += 1
            continue
        found.update(names)
        metrics["npm_maintainers_expanded"] += 1
    if due:
        log(f"[npm] maintainer expansion: {min(len(due), per_run)} accounts, {len(found)} packages")
    return found


# --- triage -----------------------------------------------------------------

def _triage(cfg: dict, name: str, http_get, log, metrics: dict, words: list[str]) -> tuple[str, str] | None:
    """Decide whether a package looks like a static site / proxy front end and
    return (entry_url, reason), or None. No tarball download."""
    n = cfg.get("npm", {})
    doc = _get_json(http_get, REGISTRY + urllib.parse.quote(name, safe="@"), log)
    metrics["npm_packuments"] += 1
    if not doc or "dist-tags" not in doc:
        return None
    version = doc["dist-tags"].get("latest")
    v = (doc.get("versions") or {}).get(version) or {}
    if "security holding package" in (v.get("description") or ""):
        metrics["npm_already_removed"] += 1
        return None  # npm already pulled it; the CDN entry rule still applies via links
    dist = v.get("dist") or {}
    files = dist.get("fileCount")
    deps = len(v.get("dependencies") or {})
    text = " ".join([name, v.get("description") or "", " ".join(doc.get("keywords") or v.get("keywords") or []),
                     (doc.get("readme") or "")[:2000]])
    word = _name_hit(text, words)
    static_like = (files is not None and files <= int(n.get("max_files", 60)) and deps == 0)
    if word in GENERIC_WORDS and not static_like:
        metrics["npm_triaged_generic_word"] += 1
        return None  # 'game' in a library with dependencies: an engine or widget kit
    if not word and not static_like:
        return None
    # File listing from jsDelivr (also primes the CDN cache, harmless).
    # jsDelivr wants @scope/name literally; the registry wanted the slash encoded.
    listing = _get_json(http_get, f"{JSDELIVR_API}{urllib.parse.quote(name, safe='@/')}@{version}?structure=flat",
                        log, timeout=45)
    names: list[str] = []
    if listing and isinstance(listing.get("files"), list):
        names = [f.get("name", "").lstrip("/") for f in listing["files"] if isinstance(f, dict)]
    markers = [f for f in names if MARKER_RE.search(f)]
    if markers and all(INCIDENTAL_DIR_RE.search(f) for f in markers):
        metrics["npm_triaged_incidental"] += 1
        return None  # pages only under test/example/docs: a library's fixtures
    markers = [f for f in markers if not INCIDENTAL_DIR_RE.search(f)]
    if names and not markers:
        metrics["npm_triaged_no_markers"] += 1
        return None  # listed, and nothing page-like inside: a library
    if not names and not (word and static_like):
        metrics["npm_triaged_unlisted"] += 1
        return None  # no listing: only a static-shaped package with a word is worth a fetch
    entry = None
    for pref in ENTRY_PREFERENCE:
        if pref in markers:
            entry = pref
            break
    if entry is None:
        pages = sorted((f for f in markers if re.search(r"\.(html?|svg)$", f, re.I)), key=len)
        entry = pages[0] if pages else (sorted(markers, key=len)[0] if markers else "index.html")
    reason = f"word:{word}" if word else f"static:{files}files,0deps"
    if markers:
        reason += f",markers:{len(markers)}"
    return f"{CDN}{name}@{version}/{entry}", reason


def discover(cfg: dict, state: dict, http_get, log, metrics: dict) -> list[tuple[str, str]]:
    """Return [(url, source)] of package entry files worth fingerprinting.
    source is 'npm:<direction>:<package>'. Updates npm_* keys in state."""
    n = cfg.get("npm", {})
    if not n.get("enabled"):
        return []
    now = dt.datetime.now(dt.timezone.utc)
    last = state.get("npm_last")
    if last and (now - dt.datetime.fromisoformat(last)).total_seconds() / 3600 < n.get("interval_hours", 2):
        log("[npm] skipped (ran recently)")
        return []
    seen: dict[str, str] = state.setdefault("npm_seen", {})
    cutoff = (now - dt.timedelta(days=int(n.get("remember_days", 30)))).date().isoformat()
    for k in [k for k, d in seen.items() if d < cutoff]:
        del seen[k]

    words = list(dict.fromkeys(SEED_WORDS + list(n.get("extra_words", [])) + learned_words(state)))
    state["npm_words_learned"] = [w for w in words if w not in SEED_WORDS and w not in n.get("extra_words", [])]
    metrics["npm_words_learned"] = len(state["npm_words_learned"])

    cands: dict[str, str] = {}
    for name in _changes(cfg, state, http_get, log, metrics, words):
        cands.setdefault(name, "changes")
    for name in _search(cfg, http_get, log, metrics, words, seen):
        cands.setdefault(name, "search")
    for name in _maintainers(cfg, state, http_get, log, metrics):
        cands.setdefault(name, "maintainer")
    new = {k: v for k, v in cands.items() if k not in seen}
    per_run = int(n.get("max_triage_per_run", 300))
    out: list[tuple[str, str]] = []
    today = now.date().isoformat()
    for name, direction in list(new.items())[:per_run]:
        seen[name] = today
        hit = _triage(cfg, name, http_get, log, metrics, words)
        if hit:
            url, reason = hit
            out.append((url, f"npm:{direction}:{name}"))
            metrics["npm_candidates"] += 1
            log(f"[npm] {name} ({direction}; {reason}) -> {url}")
    metrics["npm_packages_triaged"] += min(len(new), per_run)
    state["npm_last"] = now.isoformat(timespec="seconds")
    log(f"[npm] {len(cands)} packages seen, {len(new)} new, {len(out)} candidates")
    return out
