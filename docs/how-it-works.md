# How the feed is built

The collector (`collector/collect.py`) runs in GitHub Actions hourly during school hours (weekdays 6am–5pm Central) and every 4 hours otherwise. Each run goes through the five stages below, and every check in them is counted. The counts from the most recent run are published automatically in **[latest-run.md](latest-run.md)**.

```
 1. COLLECT                2. DISCOVER                     3. FILTER            4. VERIFY (live)         5. PUBLISH
 ───────────               ───────────                     ─────────            ────────────────         ─────────
 14 curated lists   ──┐    GitHub repo search  ──┐
                      │    README link scan      │
                      │    Student link lists    ├──► links ──► 8 filter  ──► fetch + fingerprint ──► domains.txt
                      │    Certificate logs      │              checks         (game / proxy /          domains-priority.txt
                      │    CDN owner expansion   │                              loader / listed)        urls.txt
                      │    CDN code search     ──┘                                    │
                      └──────────────────────────────────────────────────────────────┴──► (trusted lists skip live checks)
```

---

## Stage 1: Curated lists

**What:** downloads the community-maintained gaming blocklists enabled in `config/sources.toml → [[lists]]` (6 of 14 as of 2026-12-02: josuha, nuneze54, the three CasCas2 school lists and the hijacked-subdomain gist). The other eight — UT1, its adblock re-publication and six small general-gaming lists — are kept in the config but disabled: FortiGuard's Games and Gambling categories already cover them, none overlapped a confirmed proxy, and they were the source of nearly every false positive. Set `enabled = true` on an entry to restore it.

| Check | What it does |
|---|---|
| Download | Fetches each list. If a list is unreachable, the last good copy in `data/lists/` is used, so an outage never empties the feed. |
| Format parsing | Understands five formats: hosts file (`0.0.0.0 x`), adblock (`\|\|x^`), plain domains, the UT1 university tarball, and AdGuard's services JSON. |
| Rule rejection (adblock) | Skips exception rules (`@@`), cosmetic and regex rules, and rules that only target one path (`\|\|host/path`), which can't be expressed as a whole-domain block. |
| Normalization | Lowercases, strips schemes, ports, paths and `www.`, converts international names to ASCII, and rejects IP addresses, whole-TLD rules (`\|\|games^`) and malformed names. |
| Trust tier | **Trusted** lists go straight to the feed. **Untrusted** lists are sent to Stage 4 to be checked live first: a stale gist, and the nuneze54 list (eval-first since 2026-12-15). The josuha list is moving to eval-first too (see the switch-over row). |
| Switch-over (eval-first) | A list set with `scope = "bypass"` while still `trusted = true` stays in the feed while its entries are checked like discoveries, at most 900 new ones per run (`eval_first_max_per_run`). The run report shows the remaining backlog. At 0 the list is set to `trusted = false`, and the next run is started with *allow shrink*. Bypass sites students reached that can't be confirmed from their page (Eaglercraft relays, sites that refuse scanners) are added to `seeds/confirmed.txt` first. |
| Scope check (eval-first lists) | A list set with `scope = "bypass"` only contributes sites in this feed's scope. Proxies and loaders always qualify; a game site qualifies only if it is on a free-hosting or tunnel platform, or names itself an unblocked, school or proxy site in its hostname, title or page markers. Ordinary game sites and game platforms are left out and recorded as "out of scope", for the FortiGates' Games category to handle. |
| Dead-domain maintenance | See below. |

Counted in latest-run.md as *Curated lists downloaded* and *List entries parsed and normalized*.

### Dead-domain maintenance

Curated lists rarely remove anything, so many of their entries are domains that no longer exist. Each still takes an entry on every FortiGate. To keep the feeds to live threats, the collector checks list domains in the DNS on a rolling schedule (`collector/liveness.py`, `config/sources.toml → [liveness]`):

| Rule | Detail |
|---|---|
| What counts as dead | Only an NXDOMAIN answer ("this name does not exist"), confirmed by two resolvers (Cloudflare and Google). Timeouts, server errors and names that exist without an address never count. |
| When it's dropped | After 3 NXDOMAIN answers spread over at least 14 days. |
| Schedule | Up to 6,000 domains per run. Live domains are re-checked every 14 days; failing and dropped ones every 3 days. |
| Coming back | A dropped domain that resolves again returns to the feed on the next run. |
| Never pruned | Sites the collector confirmed itself (they have their own 60-day rule, see *Aging*) and reviewer confirmations in `seeds/confirmed.txt`. |
| Network safety | If a probe shows the resolvers are unreachable or misbehaving, the whole check is skipped for that run. |

Counted in latest-run.md under *List domains checked in DNS for dead-domain maintenance* and *Dead list domains kept out of the feed*.

---

## Stage 2: Discovery

These sources find sites that no list carries yet. Everything found here becomes a *candidate link*, and none of it reaches the feed without passing Stages 3 and 4.

### 2a. GitHub repository search

| Check | What it does |
|---|---|
| Topic searches | Repositories tagged `unblocked-games`, `unblockedforschool`, `unblockers-for-school`, `gn-math`, `eaglercraft`, `browser-games` and 6 more, pushed in the last 120 days. |
| Keyword searches | 3 free-text searches, such as *"unblocked games"* in names and descriptions. |
| Homepage harvest | Each repository's *website* field, and its GitHub Pages address, become candidates. |
| README link scan | The README of every repository that changed since the last run (up to 300 per run) is scanned for links. |
| Hint filter (README only) | A README link is kept only if it's on a free-hosting platform, or its URL contains a game or bypass word (`game`, `unbl`, `ubg`, `arcade`, `math`, `proxy` and others). This drops thousands of unrelated documentation links. |

### 2b. Student link lists ("aggregators")

Nine pages that students pass around, each listing hundreds to thousands of live mirror links (`config/sources.toml → [aggregators]`). Every link on every page becomes a candidate.

### 2c. Certificate Transparency

Every HTTPS site needs a public certificate, so a search of the public certificate logs for names containing bypass keywords (`unblocked`, `ubg`, `gn-math`, `eaglercraft`, `scramjet`, ... in `config/sources.toml → [ct]`) finds new sites within hours of their creation, before any link list has them. Optional **look-alike terms** (`lookalike_terms`: the short names of member districts, co-ops and ESUs) catch sites built to impersonate a school, such as a `<school>-coop.org` subdomain that FortiGuard rates as Education.

- **Source:** crt.sh's public PostgreSQL interface (`host crt.sh, db certwatch, user guest`), which accepts a date window, so each term returns only the last `lookback_days` (7) of certificates in seconds. The JSON web endpoint is the automatic fallback; it has no date filter and is often slow, which is why earlier runs examined only a handful of certificates.
- **Cadence:** at most one sweep every `interval_hours` (6). An unreachable run leaves the timestamp alone so the next run retries.
- **What it can and cannot see:** platforms that issue one certificate per site (`it.com`, `ts.net`, `web.app`, `edgeone.dev`, dynamic-DNS providers) and custom domains show up here. Platforms with a wildcard certificate (`pages.dev`, `github.io`, `vercel.app`, `netlify.app`, `workers.dev`) never list individual sites in CT; the other sources cover those.
- **Noise control:** wildcard-DNS and throwaway services in `skip_domains` are dropped; short terms must sit inside one label piece (`ubg77`, `my-ubg`), so `ubg` does not match `club-grand`.

Counted in latest-run.md as *Certificate Transparency queries*, *Certificate names examined* and *names matching a keyword or look-alike term*.

### 2d. CDN loaders: owner expansion

Students increasingly avoid domains entirely. They put a game or proxy *loader* file in a GitHub repository and open it through a free public CDN, for example `cdn.jsdelivr.net/gh/<owner>/<repo>@main/index.svg`. See [CDN loaders](#cdn-loaders) below.

| Check | What it does |
|---|---|
| Owner listing | For every GitHub owner with at least one confirmed loader, all of their repositories are listed (newest 40, once a day, up to 40 owners per run). |
| Repository file listing | jsDelivr's file API lists the files in each repository. |
| Entry-file selection | Up to 6 files per repository that could be opened as a page are picked: `index.*` first, then `.svg`, then `.html`. Scripts, styles and images are ignored. |

### 2e. CDN loaders: GitHub code search

Uses the `CODE_SEARCH_TOKEN` repository secret, a fine-grained read-only personal access token, because GitHub's code search API returns nothing to the automatic workflow token. If the token expires, failed searches are counted under *code searches that failed* in latest-run.md. Six code searches for the loader signature: a full-screen SVG (`position:fixed`, `inset:0`, `100vw`) that embeds HTML through `<foreignObject>` and loads an `<iframe>` or `<script>`. Each matching file becomes a candidate. This is how owners nobody has reported yet are found.

### 2f. New CDN and mirror detection

Students move to whichever CDN hostname isn't blocked yet: alternate jsDelivr hostnames (`quantil.`, `originfastly.`), third-party jsDelivr clones (`cdn.jsdmirror.com`, `jsd.onmicrosoft.cn`, `cdn.staticdelivr.com`) and new services. The collector looks for them on every run, using links it has already downloaded:

| Check | What it does |
|---|---|
| Path shape | Any link on a host we don't track whose path looks like a file CDN is held aside instead of being treated as a normal site. The shapes are `/gh/<owner>/<repo>@<ref>/…`, `/npm/<pkg>@<ver>/…`, `/<pkg>@<ver>/x.html`, and `/<owner>/<repo>/main/x.svg`. The allowlist doesn't apply here, because new `*.jsdelivr.net` hostnames are the likeliest mirrors. |
| Owner evidence | The host is tested only if its links reference **2 or more different owners or packages**, or **any owner we've already confirmed**. A single site that happens to have a CDN-like path isn't enough. |
| Loader confirmation | Up to 3 sample links (confirmed owners first) are fetched. If one serves a loader, game or proxy, the host is **confirmed**. |
| Activation | A confirmed host is registered as a mirror straight away. Every owner, repo and package entry in `urls.txt` is written for it from that run on, and its links are processed as CDN files. |
| Safety | A shaped host is **never** blocked as a whole domain, whether or not it's confirmed. Getting it wrong can only make blocking narrower. |
| Notification | Confirmed hosts are listed in `review/new-cdns.txt`, with *suspect* and *watch* hosts below them. A **GitHub issue** labelled `new-cdn` is opened once per host, with a to-do list: add it to the Chrome URL blocklist, and make it permanent in `seeds/cdn-mirrors.txt`. |

A host is also confirmed as a mirror when it serves a **byte-identical file** to the reference CDN for the same path. That works even for plain script files, such as a game engine, that carry no loader markup.

### 2g. urlscan.io search

urlscan.io indexes millions of web pages that people and security tools submit for scanning. Every 6 hours the collector searches the last 3 days of scans for pages that load the web-proxy frameworks' own files (`uv.bundle.js`, `scramjet.all.js`, `baremux/worker.js`, `epoxy/index.mjs`) or are titled "unblocked games".
- **Noise filtering:** wildcard-IP and throwaway dynamic-DNS services (`sslip.io`, `nip.io` and others), machine-generated names (repeated labels, very deep names), and phishing kits built on the same proxy code (names containing *billing*, *signin*, *netflix* and the like) are skipped.
- **Per-domain cap:** at most 3 hits per domain per run.
- **Key:** none is needed. An optional `URLSCAN_API_KEY` repository secret raises the rate limits.

### 2h. GitHub organisations, and learning from blocked pages

- The repositories of the web-proxy framework authors (MercuryWorkshop and Titanium Network) are listed each run, and their homepages harvested like any other repository.
- Every page confirmed as a game or proxy site has its **script URLs** recorded:
  - **Game engines.** A GitHub owner whose code the page loads from CDN mirrors becomes a **confirmed engine** when the page loads it through **3 or more mirrors** (a fallback chain, which legitimate sites never use), or when 2 or more confirmed sites load it and its name looks game or bypass related. Engines are blocked at owner level on every mirror, so the site breaks on whatever domain it moves to next.
  - **Unknown mirrors.** Script URLs on unknown hosts with a CDN path shape are re-queued on the next run, where step 2f tests them as possible mirrors.

Counted in latest-run.md under *GitHub repository searches* through *Sites re-queued after a fingerprint upgrade*.

### 2i. YouTube

Videos titled "new unblocked websites for school 2026" are the main way links reach students; the site is in the description or pinned in the comments. The collector finds those videos four ways, cheapest first, and harvests the links from each relevant video's title, description and top 20 comments:

- **Watch list:** `seeds/youtube-watch.txt` holds videos and channels a person reported (a URL, an id or an `@handle`). A reported video is read whatever its title says; a reported channel is followed straight away.
- **Followed channels:** a channel that has posted 2 or more relevant videos is followed for 45 days. Its upload list is checked on every sweep (about every 4 hours) for 1 quota unit, so new videos are found within hours however they are titled.
- **Re-reads:** each relevant video is read again daily for 5 days, because the link is often pinned in a comment or added to the description after upload. A video that has disappeared since (deleted, private or taken down) is listed in `review/youtube.txt` with the hosts it advertised.
- **Searches:** twice a day, the queries in `config/sources.toml → [youtube]`. `queries` run every search sweep, newest first, over the last 7 days; a query that comes back full of unseen videos gets a second page. `rotating_queries` are low-yield queries (a named proxy or filter product) that take turns, three per sweep. `relevance_queries` are ordered by relevance over 30 days, which is what a student typing the query is shown. `{year}` in a query is filled in.

Sweeps run about every 4 hours; only the searches are limited to twice a day. `review/youtube.txt` is rewritten every run with what each query has found (videos returned, new, relevant, links), title phrases from relevant videos that no query covers (suggested queries, for a person to add), the channels being followed, and removed videos. Tune the query lists from it.

- **Relevance gate:** only videos whose title or description mentions unblocking, proxies, bypassing a filter, school or Chromebooks are read further, so a query that returns ordinary gaming videos costs no extra quota.
- **De-obfuscation:** `site [dot] com`, `(dot)`, `hxxp://`, split `https : //` and bare domains without a scheme are all read as links.
- **Noise:** the uploader's own socials, Discord invites, donation pages and YouTube itself are dropped before the filters; everything else goes through the normal filter chain and live fingerprint. `youtube:` counts as a dedicated bypass source (like `urlscan:`), so the stalled-site rules in Stage 4 apply to its links.
- **Object-storage buckets:** the first sweep showed proxy front ends served straight from public buckets with education-flavoured names (`<name>.s3.amazonaws.com`, `<name>.<region>.linodeobjects.com`, Bunny CDN zones). A hostname that is one bucket or zone (`is_bucket_host()` in `hostutil.py`: S3 virtual-hosted, GCS, Linode, DigitalOcean Spaces, Azure Blob, Cloudflare R2, Alibaba OSS) can be blocked on its own even though its service is allowlisted; the shared service hosts never are. Path-style bucket links (`s3.amazonaws.com/<bucket>/...`) become URL entries via `seeds/url-platforms.txt`.
- **Key and quota:** set the `YOUTUBE_API_KEY` repository secret (Google Cloud → YouTube Data API v3 → API key, restricted to that API). Without it the source is skipped and counted. Since June 2026 the API has two allowances, both reset at midnight Pacific: 100 search calls a day, and 10,000 units a day for everything else. Searches run twice a day (about 30 calls each); the collector counts its search calls per Pacific day and stops at `search_calls_per_day` (90), leaving the rest of the sweep for a later run. A dry run with searches draws on the same 100, so avoid more than one a day. Channel upload lists, re-reads and comments cost 1 unit each and use a few hundred units a day; `quota_budget` caps one sweep.

Counted in latest-run.md under *YouTube searches*, with channels followed, videos examined, relevant, re-read and removed, links harvested (split into description, comments and added-after-upload) and quota units used.


### 2j. npm registry watcher

A package containing an `index.html` or `index.svg` is a web page at `cdn.jsdelivr.net/npm/<name>/index.html` the moment it is published — no domain, no hosting account, nothing for a category filter to rate (the `opiumbest` sample). Stage 2a–2f only catch such a package once a link to it appears somewhere; this watcher finds them at publish time, from three directions (`config/sources.toml → [npm]`, no API key):

- **Changes feed:** `replicate.npmjs.com/_changes` lists every publish on the registry. The cursor starts at "now" on the first run (no backfill) and advances each run; package names are matched against the bypass words and the decoy vocabulary. Short words (`ubg`, `wisp`) must stand alone, so `ubg` does not match `subgraph`.
- **Registry search:** the same words as search queries, keeping new or recently updated packages.
- **Maintainer expansion:** every npm account behind a confirmed package has all of its other packages checked daily. Decoy-named packages (`career-plans`, `classroomduck`) are found this way, since the same account publishes the next one.

**Triage without downloading:** a package's packument gives its file count and dependencies (a static site has a handful of files and none), and jsDelivr's file-listing API says whether an `index.html`/`index.svg`, `sw.js` or a proxy framework file is inside. Only then is the entry file handed to the candidate pipeline as a `cdn.jsdelivr.net/npm/...` URL, where the live fingerprint and per-package URL entries work exactly as for packages found through links. Packages npm has already replaced with a security-holding package are counted and skipped.

**Learned decoy vocabulary:** words that recur in the names of confirmed packages and confirmed discovered hosts across at least three different domains (`games`, `math`, `study`, `arcade`, `unblocker`, and operator brand names such as `bloxcraft`) are added to the name filter and to the search queries automatically. The current list is in `state.npm_words_learned` and counted in latest-run.md, so the filter follows the naming fashion without a config edit. `extra_words` in `[npm]` adds your own.

Counted in latest-run.md under *npm registry*.

---

## Stage 3: Filtering

Every candidate link from Stage 2 passes through these checks, in order. The first matching rule decides what happens to it.

| # | Check | Result |
|---|---|---|
| 1 | **Shared CDN?** Recognizes every known GitHub/npm file CDN host: 9 built in (jsDelivr's cdn, fastly, gcore and testingcf hostnames, unpkg, esm.sh, statically, and two githack hosts), plus `seeds/cdn-mirrors.txt` and any auto-detected mirrors (2f), in 5 URL styles. | Becomes a **CDN file** candidate, tracked by owner, repo and file. |
| 1′ | **CDN-shaped link on a host we don't track?** | Held for new-CDN detection (2f). Never becomes a whole-host candidate. |
| 1a | ↳ Is the file something you can open as a page (`.svg`, `.html`)? | If not (`.js`, `.css`, images), dropped. Legitimate sites load these from CDNs every day. |
| 1b | ↳ Is it in a test or fixture folder (`tests/`, `LayoutTests/`, `fixtures/`, `xss*`, fuzzing corpora)? | Dropped. Browser and SVG test suites contain scripted SVGs on purpose. |
| 1c | ↳ Is the owner on `seeds/cdn-owner-allow.txt` (Bootstrap, jQuery, Simple Icons, Devicon, Font Awesome, and others)? | Dropped. |
| 2 | **Path-level platform?** Google Sites, Google Apps Script and CodeHS (`seeds/url-platforms.txt`). | Becomes a **URL** candidate, cut to the part that identifies one site, for example `sites.google.com/view/<name>` or `script.google.com/macros/s/<id>`. |
| 3 | **Allowlist?** `seeds/allow.txt`: core infrastructure, `.edu`, `.gov`, `.mil`, and classroom tools. | Dropped. The allowlist wins over every source. |
| 4 | **Known non-game service?** 76 services that show up in READMEs (badges, Discord, Patreon, documentation sites). | Dropped. |
| 5 | **Bare hosting platform or CDN network?** For example `pages.dev`, `github.io`, `akamaihd.net` or `edgesuite.net` itself. | Dropped. Individual subdomains, such as one game's CDN hostname, are fine, but the network as a whole is never blocked. |
| 6 | **README hint** (README links only; see 2a). | Dropped if there's no hint. |
| 7 | **Already on a trusted list?** | Skips the live check, because it's already in the feed. |
| 8 | Everything else | Becomes a **host** candidate. |

Counted in latest-run.md as *Links examined by the filters* and the *dropped:* rows.

---

## Stage 4: Live verification

Each candidate is fetched the way a browser would, and the content is fingerprinted. Up to 1,500 hosts or URLs and 1,500 CDN files are checked per run, newest first, using 32 parallel workers with a 10-second timeout.

### Fingerprints

| Verdict | What it looks for |
|---|---|
| **game** | Any one *strong* signal: "unblocked games", GameDistribution, Unity WebGL loaders, Ruffle (Flash), EmulatorJS, Eaglercraft, gn-math, `games.json` game catalogs, "games for school" and others (20 patterns). **Or** three or more *weak* signals, such as well-known titles (Retro Bowl, Slope, Cookie Clicker, Geometry Dash, 1v1.lol, Bitlife and others; 42 patterns). **Or** a game-like page title plus one specific title. |
| **proxy** | Web-proxy frameworks: Ultraviolet (`__uv$config`, `uv.bundle.js`, `/uv/service/`, `Ultraviolet.codec`), Scramjet (`/scram/scramjet.all.js`, `$scramjetLoadController`, `ScramjetServiceWorker`), Wisp, bare-server, bare-mux (`BareMux.BareMuxConnection`), Epoxy and libcurl transports, the reference apps' DOM ids (`uv-form`, `sj-address`…), Rammerhead, Interstellar, Holy Unblocker, and **MasqrProject** (device-locked access that hides a proxy until a device is authorized). 30 patterns. |
| **loader** (SVG, anywhere) | An SVG that embeds HTML (`<foreignObject>` with an XHTML body), contains something active (`<iframe>`, `<script>`, `srcdoc`, `atob()`, `document.write`, `window.open`, `location.*`, dynamic `import()`), **and** either covers the whole screen or actively navigates or decodes. A script inside an SVG that redirects or writes the page also counts. Real icons and logos never do this. |
| **loader** (HTML, CDN files only) | A full-screen `<iframe>`, `document.write(atob(...))`, a large `srcdoc` payload, an `about:blank` pop-up cloak, or a **tab cloak**: a page whose title copies a school tool (Google Classroom, Docs, Clever, Canvas, Schoology, IXL, GoGuardian and 15 others) but is served from a CDN, where no real one lives. |
| **listed** | A Google Sites or Apps Script page that appears on a student link list. These pages render their content inside Google's sandbox, so they rarely fingerprint, but being on a bypass list is enough evidence. |
| **alive** | Reachable, but nothing matched. The candidate goes to the automatic retry queue, `review/pending.txt` on the `state` branch, and is re-checked daily. After 3 checks without a match it is rejected. |
| **dead** | DNS failure, connection error, or HTTP 404/410/5xx. After 3 dead checks the candidate is rejected. |

### Extra checks during verification

| Check | What it does |
|---|---|
| Script follow-through | Pages that are only a thin loading shell get their first 3 same-site scripts fetched and fingerprinted too. |
| Popularity guard (discovered sites only) | Uses the Tranco research ranking of the top 100,000 domains, refreshed weekly. A discovered site in the **top 10,000** (for example `nytimes.com`) is never blocked automatically. It goes to `review/held.txt` for a person to decide. Curated lists aren't affected. |
| Homepage guard (established sites) | For a ranked but less popular site (10,000–100,000), a game page deep inside it (`site.com/games/x`) only blocks the whole domain if the **homepage** is a game or proxy site too. Unranked, obscure domains skip this on purpose, because disguised bypass sites hide their games behind a decoy homepage. Free-hosting subdomains (`user.github.io`) count as the author's own site. |
| Decoy swap | Some sites show a harmless decoy, such as a fake school-district homepage, then fetch another page from the same site and write it over the decoy (`fetch("/app.html")` … `document.write`). The collector follows the swap and fingerprints the page that replaces the decoy. |
| Domain-shadowing signals | For subdomains of unrelated domains, DNS is checked for: a CNAME onto free hosting (`pages.dev`, `vercel.app`, `github.io`, `b-cdn.net` and others); the shadowing-kit trick of a CNAME named after the hostname with dots as hyphens; and the subdomain pointing at different servers than its parent. A site from a student list or urlscan with a shadowing CNAME but no fingerprint (often a Masqr-locked proxy) is **held for review** rather than ignored. All signals, plus parent domains with bursts of 3 or more new subdomains, are listed in `review/shadowing.txt`. |
| Stalled sites from student bypass lists | Many proxy front ends build their page with JavaScript or are locked to authorized devices, so their markup never matches a fingerprint ("stalled"). For sites from the **dedicated student bypass lists and urlscan only** (README links and catalogs are excluded, because most of their stalled links are ordinary pages), and only for **subdomains of unranked domains or free-hosting subdomains**, the collector decides by **page identity**:
  1. **Clone:** the whitespace-normalized page is identical to a confirmed bypass page, or the same page is served by **3 or more** hosts from those lists (proxy templates deployed across hijacked subdomains). Tiny pages, web-server or parking defaults, and spam titles (casino, adult) never count.
  2. **Impersonation:** the title names a known service (Coursera, IXL, Canvas, Google Classroom, ClassLink, NASA… 19 in `config/sources.toml`), but the site is a subdomain of an unrelated domain.
  3. **Second signal:** anything else with a shadowing CNAME or a service worker goes to `review/held.txt`. The rest stays in the retry queue.

  In testing on 2,419 sites from the student list, this blocked 214 stalled sites in 12 clone templates plus 10 impersonations, and held 1. |
| Fingerprint upgrades | When the signatures change (`FINGERPRINT_VERSION`), sites the collector had given up on are re-checked once with the new signatures. |
| Redirect capture | When a confirmed site redirects to a different domain (often a custom domain behind a github.io mirror), the landing domain is added too. |
| Cloudflare tolerance | 401, 403, 429 and 503 responses count as *alive*, not *dead*, because they're usually bot challenges. |
| Re-verification | Confirmed entries are re-checked every 7 days. One that stops matching stays in the feed but is flagged for review. |
| Aging | A confirmed discovery that hasn't been alive for 60 days is removed. Unconfirmed candidates not seen for 90 days are forgotten. |

Counted in latest-run.md under *Live check results*, by entry type and verdict.

---

## Stage 5: Publishing

| File | Built from |
|---|---|
| `fortigate/domains.txt` | Hand-confirmed seeds + all trusted lists (minus dead domains) + confirmed discovered hosts, minus the allowlist and bare platforms. Registrable domains are written as both `example.com` and `*.example.com`, and subdomains already covered by a wildcard are dropped. |
| `fortigate/domains-priority.txt` | The same, but only the lists focused on unblocked games (no general gaming category lists). |
| `fortigate/urls.txt` | Hand-confirmed URL seeds + confirmed Google Sites and Apps Script URLs + **CDN loader entries** (below). |

Files are split at 100,000 lines (`domains-2.txt` and so on), and are only rewritten when their contents change.

### Publish safety check

Before anything is committed, `collector/check_feed.py` reads every output file and **fails the run** if it finds:

* a domain covered by `seeds/allow.txt`;
* a hosting platform or CDN network as a whole (`pages.dev`, `edgesuite.net`, `akamaihd.net` and so on, from `seeds/platforms.txt`); or
* any of about 30 **critical domains hard-coded in the checker**: Google (`google.com`, `googleapis.com`, `gstatic.com`, `googlehosted.com` for custom-domain Google Sites, `gvt1/2/3.com` for Chrome and ChromeOS updates and Play Store, `ggpht.com`, `1e100.net`), Android (`android.com`), YouTube, Microsoft 365 including its sign-in content (`msauth.net`, `msftauth.net`), Apple, GitHub, jsDelivr, unpkg, Cloudflare, AWS, the **Amplify** curriculum and assessment platform (`*.amplify.com`), and the `.edu` and `.gov` TLDs.

One narrow exception: a single **Google Cloud Storage bucket** address (`<bucket>.storage.googleapis.com`) may be blocked even though `googleapis.com` is protected. Each bucket belongs to one owner and never serves a Google service, and bypass sites host copies in buckets named after school tools (for example `canvas-lms`). An allowlist entry for that bucket, or for `*.storage.googleapis.com`, still wins.

Because the critical list lives in code rather than in `allow.txt`, a mistaken edit to the allowlist still can't publish a feed that breaks Chromebooks. A failed check stops the workflow before the commit step, so the FortiGates keep pulling the last good feed, and the failure shows up in GitHub Actions.

<a id="cdn-loaders"></a>
### CDN loader entries

A single loader is reachable through many CDN addresses, so each confirmed finding is written for **every mirror**:

| Finding | Entries written |
|---|---|
| GitHub owner with **≥ 2** confirmed loader repos (`owner_promote_min`) | **Owner level**: `<mirror>/gh/<owner>/` on every GitHub-serving mirror, plus the `/combine/gh/` form on each jsDelivr-style mirror, `esm.sh/gh/`, statically, and the githack hosts. That's 24 entries with the current 16 mirror hosts, doubled if the owner name has capitals, so both spellings match. Every current and future repo from that owner is covered. |
| GitHub owner with 1 confirmed repo | **Repo level**: the same mirrors, for that repo only, in both `repo/` and `repo@` forms (to cover pinned versions). |
| npm package | **Package level**: `<mirror>/npm/<pkg>` on every jsDelivr-style mirror, plus `unpkg.com/<pkg>` and `esm.sh/<pkg>` and its aliases, in both `/` and `@` forms. |

The mirror list grows on its own (2f), so entries for owners already in the feed are rewritten for a new mirror on the run that detects it.

`url_entry_style` in `config/sources.toml` switches entries between prefix form (`.../gh/owner/`) and wildcard form (`.../gh/owner/*`), depending on how your FortiOS version matches URL-list entries.

---

## Proxy server IPs (`fortigate/proxyips.txt`)

Some operators run one dedicated server and keep pointing new names at it: hijacked subdomains, wildcard-DNS names and typosquats, often behind a Cloudflare challenge that stops automated checks. The server's address is the stable part, so the collector publishes it as an **IP address feed**.

| Step | What it does |
|---|---|
| Resolve | Confirmed sites, and stalled sites from the student bypass lists, are resolved once a day (up to 4,000 per run). |
| Group by server | Names are grouped by IP address. |
| Shared-hosting screen | A server is skipped if any of its names is a free-hosting subdomain, an allowlisted site, or a ranked (popular) site itself, or if the IP is private or in Cloudflare's or another known shared range (`shared_ranges`). |
| Evidence | **Automatic:** 2 or more confirmed *bypass-grade* names (from student bypass lists or urlscan, or confirmed as proxy, clone, impersonation or loader), making up at least 60% of the server's names. Ordinary game sites found on GitHub don't count, because they usually sit on shared platforms. **Reviewed:** `seeds/proxyips-confirmed.txt`. **Held:** 3 or more stalled names with proxy or decoy naming (`rammer`, `schooloqy`, `edu`, `math`…) go to `review/held.txt` as one `ip:<address>` item. |
| Network owner | Each candidate's owner (ASN) is looked up with RIPEstat and cached for 30 days. Cloud, CDN, PaaS, parking and shared-hosting networks (`excluded_asns`, `excluded_owner_patterns`) are never published, even with strong evidence, and neither is an IP whose owner can't be looked up. |
| Expiry | An IP is dropped after 30 days with no qualifying name pointing at it (reviewed seeds stay). |
| Safety check | Every published IP must be public IPv4 outside the excluded ranges, and must not be an address any critical service (Google, Microsoft 365, Apple, GitHub, jsDelivr, Amplify and others) currently resolves to. |

In testing on the live state (about 5,200 resolved sites), 16 servers qualified, all on dedicated VPS or business hosting (OVH, Interserver, Psychz, netcup, ReliableSite, an AT&T business line), carrying 7 to 77 bypass names each. 10 candidates were excluded by network owner (AWS/CloudFront, Vercel front ends, domain parking, free hosting) and 3 were held for review.

## Daily review

Each school day at 7:13 AM Central, a scheduled Claude review session goes through `review/held.txt`, the confirmed and suspect hosts in `review/new-cdns.txt`, and any open `new-cdn` issues. For each one it visits the site, decides block, dismiss, allow or mirror, records the decision with a reason in the matching seed file, and opens **one pull request** for a person to approve. It never merges anything itself. Nothing changes in the feed until the PR is merged.

## Human controls

| File | Effect |
|---|---|
| `seeds/confirmed.txt` | Domains always in the feed. |
| `seeds/confirmed-urls.txt` | URL entries always in the feed. |
| `seeds/allow.txt` | Domains never in the feed. Wins over everything. |
| `seeds/cdn-owner-allow.txt` | GitHub owners and npm packages never turned into CDN entries. |
| `seeds/cdn-mirrors.txt` | Extra CDN mirror hosts and their URL style. Make an auto-detected mirror permanent here, or add `<host> ignore` to reject one. |
| `seeds/platforms.txt` | Hosting platforms that are never blocked as a whole. |
| `seeds/url-platforms.txt` | Hosts that are blocked by path, with a pattern for the part to keep. |
| `seeds/cdn-owners-block.txt` | GitHub owners or npm packages to block at owner level on every mirror, for example a game engine (`gh achroma-ubg`). Engines found automatically are added on their own. |
| `review/shadowing.txt` | Domain-shadowing signals and subdomain bursts (informational, useful for notifying a hijacked domain's owner). |
| `seeds/proxyips-confirmed.txt` | Proxy server IPs confirmed by a reviewer. Every name on these servers is blocked through `proxyips.txt`. |
| `review/held.txt` | **The only list that needs a person.** Sites held by the popularity or homepage guard, plus blocked sites whose game fingerprint disappeared. For each one: block (`seeds/confirmed.txt`), dismiss (`seeds/review-dismissed.txt`) or allow (`seeds/allow.txt`). |
| `seeds/review-dismissed.txt` | Held sites a reviewer decided not to block. The collector stops re-checking them. |
| `review/pending.txt` (on the `state` branch) | Automatic retry queue: alive but no fingerprint yet, or unreachable. Re-checked daily, and dropped after 3 failed checks. No action needed. |
| `state` branch | The collector's working state (`data/state.json`, list caches, popularity ranking, retry queue). It's overwritten every run, so `main`'s history only records feed changes. |
| `review/new-cdns.txt` | Auto-detected CDN mirrors (confirmed, suspect, watch). Each confirmed one also gets a GitHub issue. |
| `docs/latest-run.md` | The numbers from the last run. |
