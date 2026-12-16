# Latest collector run

Run: 2026-12-16 09:07 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,352 |
| GitHub repository searches | 33 |
| GitHub repositories examined | 2,021 |
| README files scanned for links | 63 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,790 |
| YouTube searches (video descriptions and comments) | 0 |
|   extra result pages fetched for full queries | 0 |
|   channels followed | 37 |
|   channel upload lists checked | 37 |
|   new videos found through followed channels | 30 |
|   videos examined | 30 |
|   videos relevant (bypass wording in title/description) | 11 |
|   videos re-read for links added after upload | 41 |
|   videos removed since they were first read | 0 |
|   links harvested | 56 |
|     from titles and descriptions | 53 |
|     from comments only | 3 |
|     added after the first read | 49 |
|   videos with comments disabled or unavailable | 2 |
|   API quota units used, searches excluded (10,000/day) | 91 |
|   search calls so far today (100/day) | 0 |
|   searches left for a later run (daily search cap) | 0 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 13,875 |
|   name hits in the changes feed | 131 |
|   registry searches (seed words, learned words, maintainers) | 21 |
|   maintainer accounts expanded | 0 |
|   maintainer accounts skipped (company-sized, >100 packages) | 0 |
|   packages triaged (packument + file listing) | 48 |
|   rejected at triage: listed but no page-like file inside | 33 |
|   rejected at triage: pages only under test/example/docs | 0 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 4 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 11 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 37 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 16 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 0 |
| CDN owners expanded (repo listings) | 3 |
| CDN owner repositories listed | 0 |
| CDN entry files found in owner repos | 0 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 374 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 2 |
| Links examined by the filters | 45,518 |
|   dropped: allowlist | 6,690 |
|   dropped: known non-game service | 410 |
|   dropped: bare hosting-platform domain | 3 |
|   dropped: README link with no game/bypass hint | 12,409 |
|   dropped: CDN file that isn't a page (js/css/img) | 1 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 10 |
| urlscan.io searches (proxy framework files, page titles) | 0 |
|   urlscan.io results examined | 0 |
|   skipped as wildcard-DNS noise | 0 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 18 |
| Sites re-queued after a fingerprint upgrade | 0 |
| Links with a CDN path shape on unknown hosts | 0 |
| Unknown hosts tested for being a new CDN/mirror | 0 |
|   live checks on those hosts | 0 |
|   new CDNs/mirrors confirmed this run | 0 |
| Discovered sites held for review: top-ranked domain | 3 |
| Discovered sites held for review: established site, only a sub-page is a game | 0 |
| Discovered sites held for review: possible domain shadowing | 0 |
| Stalled bypass-list sites blocked as clones of known bypass pages | 0 |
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
| Eval-first list sites not yet checked (backlog) | 7,372 |
| Eval-first list sites confirmed as bypass-corridor sites | 233 |
|   live sites that name themselves bypass sites (no page markers) | 4 |
|   left out as ordinary game sites (FortiGate Games category) | 206 |
| Hostnames resolved for proxy-server detection | 84 |
|   servers excluded as shared hosting | 41 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 4 |
|   proxy server IPs held for review | 1 |
| Live checks performed this run | 1,512 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 11 |
| cdn | loader | 1 |
| host | alive | 516 |
| host | dead | 527 |
| host | game | 442 |
| host | proxy | 12 |
| url | proxy | 3 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 22,894 |
| `domains-priority.txt` entries | 22,894 |
| `urls.txt` entries | 10,868 |
| `proxyips.txt` entries (proxy server IPs) | 46 |
| CDN owners blocked at owner level | 81 |
| CDN repos blocked at repo level | 31 |
| npm packages blocked | 44 |
| Game engines blocked at owner level (learned + seeded) | 29 |
| CDN mirror hosts covered | 25 |
| Waiting for a human decision (`review/held.txt`) | 11 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 2,032 |
| cdn | dismissed | 64 |
| cdn | pending | 209 |
| cdn | rejected | 2,663 |
| host | confirmed | 4,316 |
| host | dismissed | 126 |
| host | new | 6,472 |
| host | pending | 4,663 |
| host | rejected | 9,853 |
| url | confirmed | 105 |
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
