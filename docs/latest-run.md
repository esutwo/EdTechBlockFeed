# Latest collector run

Run: 2026-12-17 05:14 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,352 |
| GitHub repository searches | 33 |
| GitHub repositories examined | 2,038 |
| README files scanned for links | 57 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,819 |
| YouTube searches (video descriptions and comments) | 25 |
|   extra result pages fetched for full queries | 0 |
|   channels followed | 43 |
|   channel upload lists checked | 43 |
|   new videos found through followed channels | 1 |
|   videos examined | 20 |
|   videos relevant (bypass wording in title/description) | 19 |
|   videos re-read for links added after upload | 0 |
|   videos removed since they were first read | 0 |
|   links harvested | 34 |
|     from titles and descriptions | 34 |
|     from comments only | 0 |
|     added after the first read | 0 |
|   videos with comments disabled or unavailable | 1 |
|   API quota units used, searches excluded (10,000/day) | 63 |
|   search calls so far today (100/day) | 50 |
|   searches left for a later run (daily search cap) | 0 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 10,874 |
|   name hits in the changes feed | 152 |
|   registry searches (seed words, learned words, maintainers) | 32 |
|   maintainer accounts expanded | 9 |
|   maintainer accounts skipped (company-sized, >100 packages) | 2 |
|   packages triaged (packument + file listing) | 50 |
|   rejected at triage: listed but no page-like file inside | 47 |
|   rejected at triage: pages only under test/example/docs | 0 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 2 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 1 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 37 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 16 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 0 |
| CDN owners expanded (repo listings) | 37 |
| CDN owner repositories listed | 903 |
| CDN entry files found in owner repos | 1,306 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 377 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 2 |
| Links examined by the filters | 41,590 |
|   dropped: allowlist | 6,983 |
|   dropped: known non-game service | 277 |
|   dropped: bare hosting-platform domain | 2 |
|   dropped: README link with no game/bypass hint | 8,034 |
|   dropped: CDN file that isn't a page (js/css/img) | 2 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 10 |
| urlscan.io searches (proxy framework files, page titles) | 5 |
|   urlscan.io results examined | 306 |
|   skipped as wildcard-DNS noise | 262 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 1 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 31 |
| Sites re-queued after a fingerprint upgrade | 0 |
| Links with a CDN path shape on unknown hosts | 1 |
| Unknown hosts tested for being a new CDN/mirror | 1 |
|   live checks on those hosts | 0 |
|   new CDNs/mirrors confirmed this run | 0 |
| Discovered sites held for review: top-ranked domain | 1 |
| Discovered sites held for review: established site, only a sub-page is a game | 1 |
| Discovered sites held for review: possible domain shadowing | 0 |
| Stalled bypass-list sites blocked as clones of known bypass pages | 0 |
| Stalled bypass-list sites blocked for impersonating a known service | 0 |
| Stalled bypass-list sites held for review (second signal) | 0 |
| List domains checked in DNS for dead-domain maintenance | 23 |
|   no answer / inconclusive (re-checked later) | 23 |
|   answered 'does not exist' (NXDOMAIN) | 0 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 43 |
|   failing, not yet dropped (need 3 checks over 14 days) | 39 |
|   came back to life and returned to the feed | 0 |
| Held sites re-checked because the allowlist no longer covers them | 0 |
| Eval-first list sites not yet checked (backlog) | 0 |
| Eval-first list sites confirmed as bypass-corridor sites | 1 |
|   live sites that name themselves bypass sites (no page markers) | 0 |
|   left out as ordinary game sites (FortiGate Games category) | 1 |
| Hostnames resolved for proxy-server detection | 12 |
|   servers excluded as shared hosting | 32 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 6 |
|   proxy server IPs held for review | 1 |
| Live checks performed this run | 1,508 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 4 |
| cdn | loader | 3 |
| cdn | proxy | 1 |
| host | alive | 856 |
| host | dead | 627 |
| host | game | 11 |
| host | proxy | 5 |
| url | dead | 1 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 23,024 |
| `domains-priority.txt` entries | 23,024 |
| `urls.txt` entries | 10,989 |
| `proxyips.txt` entries (proxy server IPs) | 50 |
| CDN owners blocked at owner level | 83 |
| CDN repos blocked at repo level | 30 |
| npm packages blocked | 45 |
| Game engines blocked at owner level (learned + seeded) | 29 |
| CDN mirror hosts covered | 25 |
| Waiting for a human decision (`review/held.txt`) | 13 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 2,066 |
| cdn | dismissed | 64 |
| cdn | pending | 41 |
| cdn | rejected | 2,855 |
| host | confirmed | 6,271 |
| host | dismissed | 126 |
| host | pending | 5,202 |
| host | rejected | 14,103 |
| url | confirmed | 106 |
| url | pending | 2 |
| url | rejected | 82 |

## Lists

| List | Entries |
|---|---:|
| cascas2-classroom | 54 |
| cascas2-lite | 44 |
| cascas2-mega | 141 |
| game-proxy-gist | 393 |
| josuha-games | 13,130 |
| nuneze54-games | 2,590 |
