# Latest collector run

Run: 2026-12-04 05:05 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,350 |
| GitHub repository searches | 31 |
| GitHub repositories examined | 1,852 |
| README files scanned for links | 34 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,704 |
| YouTube searches (video descriptions and comments) | 0 |
|   videos examined | 0 |
|   videos relevant (bypass wording in title/description) | 0 |
|   links harvested | 0 |
|   videos with comments disabled or unavailable | 0 |
|   API quota units used (free tier: 10,000/day) | 0 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 10,528 |
|   name hits in the changes feed | 124 |
|   registry searches (seed words, learned words, maintainers) | 28 |
|   maintainer accounts expanded | 7 |
|   packages triaged (packument + file listing) | 125 |
|   rejected at triage: listed but no page-like file inside | 89 |
|   rejected at triage: pages only under test/example/docs | 0 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 3 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 29 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 27 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 0 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 1 |
| CDN owners expanded (repo listings) | 22 |
| CDN owner repositories listed | 495 |
| CDN entry files found in owner repos | 712 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 568 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 0 |
| Links examined by the filters | 29,975 |
|   dropped: allowlist | 9,663 |
|   dropped: known non-game service | 848 |
|   dropped: bare hosting-platform domain | 1 |
|   dropped: README link with no game/bypass hint | 9,317 |
|   dropped: CDN file that isn't a page (js/css/img) | 3 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 10 |
| urlscan.io searches (proxy framework files, page titles) | 5 |
|   urlscan.io results examined | 313 |
|   skipped as wildcard-DNS noise | 250 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 2 |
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
| List domains checked in DNS for dead-domain maintenance | 34 |
|   no answer / inconclusive (re-checked later) | 34 |
|   answered 'does not exist' (NXDOMAIN) | 0 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 0 |
|   failing, not yet dropped (need 3 checks over 14 days) | 208 |
|   came back to life and returned to the feed | 0 |
| Hostnames resolved for proxy-server detection | 3 |
|   servers excluded as shared hosting | 3 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 4 |
|   proxy server IPs held for review | 0 |
| Live checks performed this run | 36 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 16 |
| cdn | loader | 8 |
| host | alive | 5 |
| host | dead | 1 |
| host | game | 3 |
| host | proxy | 3 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 24,737 |
| `domains-priority.txt` entries | 24,737 |
| `urls.txt` entries | 7,610 |
| `proxyips.txt` entries (proxy server IPs) | 35 |
| CDN owners blocked at owner level | 70 |
| CDN repos blocked at repo level | 27 |
| npm packages blocked | 40 |
| Game engines blocked at owner level (learned + seeded) | 22 |
| CDN mirror hosts covered | 21 |
| Waiting for a human decision (`review/held.txt`) | 30 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 1,728 |
| cdn | dismissed | 23 |
| cdn | pending | 228 |
| cdn | rejected | 2,082 |
| host | confirmed | 1,595 |
| host | dismissed | 93 |
| host | pending | 69 |
| host | rejected | 7,136 |
| url | confirmed | 89 |
| url | pending | 2 |
| url | rejected | 27 |

## Lists

| List | Entries |
|---|---:|
| cascas2-classroom | 54 |
| cascas2-lite | 44 |
| cascas2-mega | 141 |
| game-proxy-gist | 393 |
| josuha-games | 13,130 |
| nuneze54-games | 2,588 |
