# Latest collector run

Run: 2026-12-30 05:13 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,352 |
| GitHub repository searches | 35 |
| GitHub repositories examined | 2,150 |
| README files scanned for links | 69 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 7,013 |
| YouTube searches (video descriptions and comments) | 25 |
|   extra result pages fetched for full queries | 0 |
|   channels followed | 114 |
|   channel upload lists checked | 114 |
|   new videos found through followed channels | 8 |
|   videos examined | 23 |
|   videos relevant (bypass wording in title/description) | 18 |
|   videos re-read for links added after upload | 79 |
|   videos removed since they were first read | 0 |
|   links harvested | 30 |
|     from titles and descriptions | 30 |
|     from comments only | 0 |
|     added after the first read | 15 |
|   videos with comments disabled or unavailable | 3 |
|   API quota units used, searches excluded (10,000/day) | 214 |
|   search calls so far today (100/day) | 50 |
|   searches left for a later run (daily search cap) | 0 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 12,263 |
|   name hits in the changes feed | 193 |
|   registry searches (seed words, learned words, maintainers) | 34 |
|   maintainer accounts expanded | 10 |
|   maintainer accounts skipped (company-sized, >100 packages) | 3 |
|   packages triaged (packument + file listing) | 49 |
|   rejected at triage: listed but no page-like file inside | 39 |
|   rejected at triage: pages only under test/example/docs | 1 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 8 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 1 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 38 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 16 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 0 |
| CDN owners expanded (repo listings) | 40 |
| CDN owner repositories listed | 931 |
| CDN entry files found in owner repos | 1,110 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 594 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 0 |
| Links examined by the filters | 47,039 |
|   dropped: allowlist | 8,290 |
|   dropped: known non-game service | 429 |
|   dropped: bare hosting-platform domain | 2 |
|   dropped: README link with no game/bypass hint | 9,958 |
|   dropped: CDN file that isn't a page (js/css/img) | 1 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 4 |
| urlscan.io searches (proxy framework files, page titles) | 5 |
|   urlscan.io results examined | 92 |
|   skipped as wildcard-DNS noise | 44 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 1 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 28 |
| Sites re-queued after a fingerprint upgrade | 0 |
| Links with a CDN path shape on unknown hosts | 0 |
| Unknown hosts tested for being a new CDN/mirror | 0 |
|   live checks on those hosts | 0 |
|   new CDNs/mirrors confirmed this run | 0 |
| Discovered sites held for review: top-ranked domain | 0 |
| Discovered sites held for review: established site, only a sub-page is a game | 0 |
| Discovered sites held for review: possible domain shadowing | 0 |
| Stalled bypass-list sites blocked as clones of known bypass pages | 0 |
| Stalled bypass-list sites blocked for impersonating a known service | 0 |
| Stalled bypass-list sites held for review (second signal) | 0 |
| List domains checked in DNS for dead-domain maintenance | 1 |
|   no answer / inconclusive (re-checked later) | 1 |
|   answered 'does not exist' (NXDOMAIN) | 0 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 1 |
|   failing, not yet dropped (need 3 checks over 14 days) | 0 |
|   came back to life and returned to the feed | 0 |
| Held sites re-checked because the allowlist no longer covers them | 0 |
| Eval-first list sites not yet checked (backlog) | 0 |
| Eval-first list sites confirmed as bypass-corridor sites | 18 |
|   live sites that name themselves bypass sites (no page markers) | 0 |
|   left out as ordinary game sites (FortiGate Games category) | 0 |
| Hostnames resolved for proxy-server detection | 2 |
|   servers excluded as shared hosting | 20 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 5 |
|   proxy server IPs held for review | 0 |
| Live checks performed this run | 160 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 2 |
| cdn | game | 1 |
| cdn | loader | 8 |
| cdn | proxy | 1 |
| host | alive | 59 |
| host | dead | 6 |
| host | game | 59 |
| host | loader | 3 |
| host | proxy | 16 |
| url | game | 5 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 9,143 |
| `domains-priority.txt` entries | 9,143 |
| `urls.txt` entries | 15,019 |
| `proxyips.txt` entries (proxy server IPs) | 59 |
| CDN owners blocked at owner level | 95 |
| CDN repos blocked at repo level | 31 |
| npm packages blocked | 47 |
| Game engines blocked at owner level (learned + seeded) | 31 |
| CDN mirror hosts covered | 30 |
| Waiting for a human decision (`review/held.txt`) | 21 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 2,333 |
| cdn | dismissed | 75 |
| cdn | pending | 17 |
| cdn | rejected | 3,181 |
| host | confirmed | 6,946 |
| host | dismissed | 305 |
| host | pending | 134 |
| host | rejected | 20,756 |
| url | confirmed | 102 |
| url | dismissed | 15 |
| url | pending | 1 |
| url | rejected | 109 |

## Lists

| List | Entries |
|---|---:|
| cascas2-classroom | 54 |
| cascas2-lite | 44 |
| cascas2-mega | 141 |
| game-proxy-gist | 393 |
| josuha-games | 13,130 |
| nuneze54-games | 2,590 |
