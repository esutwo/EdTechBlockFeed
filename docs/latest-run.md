# Latest collector run

Run: 2026-12-18 21:14 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,352 |
| GitHub repository searches | 34 |
| GitHub repositories examined | 2,059 |
| README files scanned for links | 64 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,834 |
| YouTube searches (video descriptions and comments) | 0 |
|   extra result pages fetched for full queries | 0 |
|   channels followed | 72 |
|   channel upload lists checked | 72 |
|   new videos found through followed channels | 50 |
|   videos examined | 50 |
|   videos relevant (bypass wording in title/description) | 17 |
|   videos re-read for links added after upload | 198 |
|   videos removed since they were first read | 3 |
|   links harvested | 303 |
|     from titles and descriptions | 303 |
|     from comments only | 0 |
|     added after the first read | 188 |
|   videos with comments disabled or unavailable | 10 |
|   API quota units used, searches excluded (10,000/day) | 280 |
|   search calls so far today (100/day) | 25 |
|   searches left for a later run (daily search cap) | 0 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 14,843 |
|   name hits in the changes feed | 156 |
|   registry searches (seed words, learned words, maintainers) | 21 |
|   maintainer accounts expanded | 0 |
|   maintainer accounts skipped (company-sized, >100 packages) | 0 |
|   packages triaged (packument + file listing) | 44 |
|   rejected at triage: listed but no page-like file inside | 36 |
|   rejected at triage: pages only under test/example/docs | 0 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 7 |
|   rejected at triage: no file listing and not static-shaped | 1 |
|   candidates handed to the fingerprint | 0 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 37 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 16 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 0 |
| CDN owners expanded (repo listings) | 4 |
| CDN owner repositories listed | 0 |
| CDN entry files found in owner repos | 0 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 487 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 1 |
| Links examined by the filters | 44,150 |
|   dropped: allowlist | 5,799 |
|   dropped: known non-game service | 295 |
|   dropped: bare hosting-platform domain | 4 |
|   dropped: README link with no game/bypass hint | 11,933 |
|   dropped: CDN file that isn't a page (js/css/img) | 3 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 4 |
| urlscan.io searches (proxy framework files, page titles) | 5 |
|   urlscan.io results examined | 314 |
|   skipped as wildcard-DNS noise | 222 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 19 |
| Sites re-queued after a fingerprint upgrade | 0 |
| Links with a CDN path shape on unknown hosts | 1 |
| Unknown hosts tested for being a new CDN/mirror | 0 |
|   live checks on those hosts | 0 |
|   new CDNs/mirrors confirmed this run | 0 |
| Discovered sites held for review: top-ranked domain | 0 |
| Discovered sites held for review: established site, only a sub-page is a game | 0 |
| Discovered sites held for review: possible domain shadowing | 1 |
| Stalled bypass-list sites blocked as clones of known bypass pages | 19 |
| Stalled bypass-list sites blocked for impersonating a known service | 1 |
| Stalled bypass-list sites held for review (second signal) | 2 |
| List domains checked in DNS for dead-domain maintenance | 2 |
|   no answer / inconclusive (re-checked later) | 2 |
|   answered 'does not exist' (NXDOMAIN) | 0 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 1 |
|   failing, not yet dropped (need 3 checks over 14 days) | 0 |
|   came back to life and returned to the feed | 0 |
| Held sites re-checked because the allowlist no longer covers them | 0 |
| Eval-first list sites not yet checked (backlog) | 0 |
| Eval-first list sites confirmed as bypass-corridor sites | 0 |
|   live sites that name themselves bypass sites (no page markers) | 0 |
|   left out as ordinary game sites (FortiGate Games category) | 0 |
| Hostnames resolved for proxy-server detection | 32 |
|   servers excluded as shared hosting | 29 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 3 |
|   proxy server IPs held for review | 1 |
| Live checks performed this run | 90 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| host | alive | 40 |
| host | dead | 26 |
| host | game | 9 |
| host | loader | 1 |
| host | proxy | 7 |
| url | alive | 4 |
| url | game | 1 |
| url | loader | 2 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 8,441 |
| `domains-priority.txt` entries | 8,441 |
| `urls.txt` entries | 12,401 |
| `proxyips.txt` entries (proxy server IPs) | 56 |
| CDN owners blocked at owner level | 89 |
| CDN repos blocked at repo level | 29 |
| npm packages blocked | 47 |
| Game engines blocked at owner level (learned + seeded) | 29 |
| CDN mirror hosts covered | 27 |
| Waiting for a human decision (`review/held.txt`) | 10 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 2,227 |
| cdn | dismissed | 70 |
| cdn | pending | 124 |
| cdn | rejected | 2,890 |
| host | confirmed | 6,478 |
| host | dismissed | 156 |
| host | pending | 813 |
| host | rejected | 18,823 |
| url | confirmed | 109 |
| url | dismissed | 1 |
| url | pending | 16 |
| url | rejected | 83 |

## Lists

| List | Entries |
|---|---:|
| cascas2-classroom | 54 |
| cascas2-lite | 44 |
| cascas2-mega | 141 |
| game-proxy-gist | 393 |
| josuha-games | 13,130 |
| nuneze54-games | 2,590 |
