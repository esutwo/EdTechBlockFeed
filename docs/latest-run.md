# Latest collector run

Run: 2026-12-15 17:27 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,352 |
| GitHub repository searches | 33 |
| GitHub repositories examined | 2,016 |
| README files scanned for links | 15 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,790 |
| YouTube searches (video descriptions and comments) | 26 |
|   extra result pages fetched for full queries | 1 |
|   channels followed | 20 |
|   channel upload lists checked | 20 |
|   new videos found through followed channels | 9 |
|   videos examined | 42 |
|   videos relevant (bypass wording in title/description) | 40 |
|   videos re-read for links added after upload | 0 |
|   videos removed since they were first read | 0 |
|   links harvested | 159 |
|     from titles and descriptions | 159 |
|     from comments only | 0 |
|     added after the first read | 0 |
|   videos with comments disabled or unavailable | 5 |
|   API quota units used, searches excluded (10,000/day) | 61 |
|   search calls so far today (100/day) | 49 |
|   searches left for a later run (daily search cap) | 0 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 10,001 |
|   name hits in the changes feed | 120 |
|   registry searches (seed words, learned words, maintainers) | 21 |
|   maintainer accounts expanded | 0 |
|   maintainer accounts skipped (company-sized, >100 packages) | 0 |
|   packages triaged (packument + file listing) | 15 |
|   rejected at triage: listed but no page-like file inside | 12 |
|   rejected at triage: pages only under test/example/docs | 0 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 0 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 1 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 0 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 16 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 0 |
| CDN owners expanded (repo listings) | 4 |
| CDN owner repositories listed | 39 |
| CDN entry files found in owner repos | 117 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 390 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 2 |
| Links examined by the filters | 12,431 |
|   dropped: allowlist | 1,930 |
|   dropped: known non-game service | 73 |
|   dropped: bare hosting-platform domain | 2 |
|   dropped: README link with no game/bypass hint | 87 |
|   dropped: CDN file that isn't a page (js/css/img) | 1 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 9 |
| urlscan.io searches (proxy framework files, page titles) | 0 |
|   urlscan.io results examined | 0 |
|   skipped as wildcard-DNS noise | 0 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 0 |
| Sites re-queued after a fingerprint upgrade | 0 |
| Links with a CDN path shape on unknown hosts | 0 |
| Unknown hosts tested for being a new CDN/mirror | 0 |
|   live checks on those hosts | 0 |
|   new CDNs/mirrors confirmed this run | 0 |
| Discovered sites held for review: top-ranked domain | 0 |
| Discovered sites held for review: established site, only a sub-page is a game | 0 |
| Discovered sites held for review: possible domain shadowing | 0 |
| Stalled bypass-list sites blocked as clones of known bypass pages | 13 |
| Stalled bypass-list sites blocked for impersonating a known service | 0 |
| Stalled bypass-list sites held for review (second signal) | 0 |
| List domains checked in DNS for dead-domain maintenance | 24 |
|   no answer / inconclusive (re-checked later) | 24 |
|   answered 'does not exist' (NXDOMAIN) | 0 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 43 |
|   failing, not yet dropped (need 3 checks over 14 days) | 39 |
|   came back to life and returned to the feed | 0 |
| Held sites re-checked because the allowlist no longer covers them | 0 |
| Eval-first list sites confirmed as bypass-corridor sites | 0 |
|   live sites that name themselves bypass sites (no page markers) | 0 |
|   left out as ordinary game sites (FortiGate Games category) | 0 |
| Hostnames resolved for proxy-server detection | 0 |
|   servers excluded as shared hosting | 3 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 4 |
|   proxy server IPs held for review | 0 |
| Live checks performed this run | 117 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 79 |
| cdn | loader | 38 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 22,822 |
| `domains-priority.txt` entries | 22,822 |
| `urls.txt` entries | 10,787 |
| `proxyips.txt` entries (proxy server IPs) | 45 |
| CDN owners blocked at owner level | 81 |
| CDN repos blocked at repo level | 30 |
| npm packages blocked | 44 |
| Game engines blocked at owner level (learned + seeded) | 29 |
| CDN mirror hosts covered | 25 |
| Waiting for a human decision (`review/held.txt`) | 7 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 2,031 |
| cdn | dismissed | 64 |
| cdn | pending | 215 |
| cdn | rejected | 2,640 |
| host | confirmed | 2,359 |
| host | dismissed | 126 |
| host | pending | 1,675 |
| host | rejected | 8,045 |
| url | confirmed | 102 |
| url | pending | 16 |
| url | rejected | 66 |

## Lists

| List | Entries |
|---|---:|
| cascas2-classroom | 54 |
| cascas2-lite | 44 |
| cascas2-mega | 141 |
| game-proxy-gist | 393 |
| josuha-games | 13,130 |
| nuneze54-games | 2,590 |
