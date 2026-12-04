# Latest collector run

Run: 2026-12-04 01:05 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,350 |
| GitHub repository searches | 31 |
| GitHub repositories examined | 1,851 |
| README files scanned for links | 57 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,704 |
| YouTube searches (video descriptions and comments) | 29 |
|   videos examined | 48 |
|   videos relevant (bypass wording in title/description) | 46 |
|   links harvested | 139 |
|   videos with comments disabled or unavailable | 9 |
|   API quota units used (free tier: 10,000/day) | 2,947 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 12,183 |
|   name hits in the changes feed | 123 |
|   registry searches (seed words, learned words, maintainers) | 46 |
|   maintainer accounts expanded | 25 |
|   packages triaged (packument + file listing) | 134 |
|   rejected at triage: listed but no page-like file inside | 96 |
|   rejected at triage: pages only under test/example/docs | 1 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 12 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 15 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 26 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 0 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 1 |
| CDN owners expanded (repo listings) | 40 |
| CDN owner repositories listed | 1,250 |
| CDN entry files found in owner repos | 1,357 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 570 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 0 |
| Links examined by the filters | 23,824 |
|   dropped: allowlist | 11,554 |
|   dropped: known non-game service | 140 |
|   dropped: bare hosting-platform domain | 1 |
|   dropped: README link with no game/bypass hint | 1,812 |
|   dropped: CDN file that isn't a page (js/css/img) | 3 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 11 |
| urlscan.io searches (proxy framework files, page titles) | 0 |
|   urlscan.io results examined | 0 |
|   skipped as wildcard-DNS noise | 0 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 118 |
| Sites re-queued after a fingerprint upgrade | 0 |
| Links with a CDN path shape on unknown hosts | 0 |
| Unknown hosts tested for being a new CDN/mirror | 0 |
|   live checks on those hosts | 0 |
|   new CDNs/mirrors confirmed this run | 0 |
| Discovered sites held for review: top-ranked domain | 1 |
| Discovered sites held for review: established site, only a sub-page is a game | 0 |
| Discovered sites held for review: possible domain shadowing | 0 |
| Stalled bypass-list sites blocked as clones of known bypass pages | 3 |
| Stalled bypass-list sites blocked for impersonating a known service | 0 |
| Stalled bypass-list sites held for review (second signal) | 1 |
| List domains checked in DNS for dead-domain maintenance | 52 |
|   no answer / inconclusive (re-checked later) | 34 |
|   answered 'does not exist' (NXDOMAIN) | 18 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 0 |
|   failing, not yet dropped (need 3 checks over 14 days) | 208 |
|   came back to life and returned to the feed | 0 |
| Hostnames resolved for proxy-server detection | 915 |
|   servers excluded as shared hosting | 3 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 4 |
|   proxy server IPs held for review | 0 |
| Live checks performed this run | 1,739 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 138 |
| cdn | dead | 160 |
| cdn | game | 289 |
| cdn | loader | 450 |
| cdn | proxy | 158 |
| host | alive | 293 |
| host | dead | 85 |
| host | game | 110 |
| host | loader | 8 |
| host | proxy | 22 |
| url | alive | 22 |
| url | dead | 2 |
| url | game | 1 |
| url | loader | 1 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 24,731 |
| `domains-priority.txt` entries | 24,731 |
| `urls.txt` entries | 7,337 |
| `proxyips.txt` entries (proxy server IPs) | 35 |
| CDN owners blocked at owner level | 70 |
| CDN repos blocked at repo level | 27 |
| npm packages blocked | 32 |
| Game engines blocked at owner level (learned + seeded) | 22 |
| CDN mirror hosts covered | 21 |
| Waiting for a human decision (`review/held.txt`) | 30 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 1,719 |
| cdn | dismissed | 23 |
| cdn | pending | 212 |
| cdn | rejected | 2,082 |
| host | confirmed | 1,589 |
| host | dismissed | 93 |
| host | pending | 59 |
| host | rejected | 7,136 |
| url | confirmed | 88 |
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
