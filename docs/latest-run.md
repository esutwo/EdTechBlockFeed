# Latest collector run

Run: 2026-12-16 21:04 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,352 |
| GitHub repository searches | 30 |
| GitHub repositories examined | 1,818 |
| README files scanned for links | 71 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,819 |
| YouTube searches (video descriptions and comments) | 0 |
|   extra result pages fetched for full queries | 0 |
|   channels followed | 43 |
|   channel upload lists checked | 43 |
|   new videos found through followed channels | 15 |
|   videos examined | 15 |
|   videos relevant (bypass wording in title/description) | 9 |
|   videos re-read for links added after upload | 119 |
|   videos removed since they were first read | 1 |
|   links harvested | 180 |
|     from titles and descriptions | 180 |
|     from comments only | 0 |
|     added after the first read | 108 |
|   videos with comments disabled or unavailable | 7 |
|   API quota units used, searches excluded (10,000/day) | 170 |
|   search calls so far today (100/day) | 25 |
|   searches left for a later run (daily search cap) | 0 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 16,625 |
|   name hits in the changes feed | 225 |
|   registry searches (seed words, learned words, maintainers) | 21 |
|   maintainer accounts expanded | 0 |
|   maintainer accounts skipped (company-sized, >100 packages) | 0 |
|   packages triaged (packument + file listing) | 90 |
|   rejected at triage: listed but no page-like file inside | 80 |
|   rejected at triage: pages only under test/example/docs | 2 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 4 |
|   rejected at triage: no file listing and not static-shaped | 1 |
|   candidates handed to the fingerprint | 3 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 37 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 0 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 1 |
| CDN owners expanded (repo listings) | 3 |
| CDN owner repositories listed | 0 |
| CDN entry files found in owner repos | 0 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 474 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 1 |
| Links examined by the filters | 36,080 |
|   dropped: allowlist | 4,960 |
|   dropped: known non-game service | 175 |
|   dropped: bare hosting-platform domain | 2 |
|   dropped: README link with no game/bypass hint | 5,757 |
|   dropped: CDN file that isn't a page (js/css/img) | 7 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 10 |
| urlscan.io searches (proxy framework files, page titles) | 5 |
|   urlscan.io results examined | 306 |
|   skipped as wildcard-DNS noise | 261 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 1 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 12 |
| Sites re-queued after a fingerprint upgrade | 0 |
| Links with a CDN path shape on unknown hosts | 1 |
| Unknown hosts tested for being a new CDN/mirror | 1 |
|   live checks on those hosts | 0 |
|   new CDNs/mirrors confirmed this run | 0 |
| Discovered sites held for review: top-ranked domain | 3 |
| Discovered sites held for review: established site, only a sub-page is a game | 0 |
| Discovered sites held for review: possible domain shadowing | 0 |
| Stalled bypass-list sites blocked as clones of known bypass pages | 9 |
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
| Eval-first list sites not yet checked (backlog) | 2,871 |
| Eval-first list sites confirmed as bypass-corridor sites | 272 |
|   live sites that name themselves bypass sites (no page markers) | 3 |
|   left out as ordinary game sites (FortiGate Games category) | 221 |
| Hostnames resolved for proxy-server detection | 93 |
|   servers excluded as shared hosting | 42 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 6 |
|   proxy server IPs held for review | 2 |
| Live checks performed this run | 953 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 4 |
| cdn | dead | 3 |
| cdn | loader | 6 |
| host | alive | 290 |
| host | dead | 147 |
| host | game | 494 |
| host | loader | 3 |
| host | proxy | 6 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 22,993 |
| `domains-priority.txt` entries | 22,993 |
| `urls.txt` entries | 10,830 |
| `proxyips.txt` entries (proxy server IPs) | 49 |
| CDN owners blocked at owner level | 82 |
| CDN repos blocked at repo level | 30 |
| npm packages blocked | 44 |
| Game engines blocked at owner level (learned + seeded) | 29 |
| CDN mirror hosts covered | 25 |
| Waiting for a human decision (`review/held.txt`) | 15 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 2,057 |
| cdn | dismissed | 64 |
| cdn | pending | 227 |
| cdn | rejected | 2,663 |
| host | confirmed | 5,491 |
| host | dismissed | 126 |
| host | new | 1,971 |
| host | pending | 7,067 |
| host | rejected | 10,984 |
| url | confirmed | 106 |
| url | pending | 13 |
| url | rejected | 70 |

## Lists

| List | Entries |
|---|---:|
| cascas2-classroom | 54 |
| cascas2-lite | 44 |
| cascas2-mega | 141 |
| game-proxy-gist | 393 |
| josuha-games | 13,130 |
| nuneze54-games | 2,590 |
