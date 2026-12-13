# Latest collector run

Run: 2026-12-13 01:06 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,350 |
| GitHub repository searches | 33 |
| GitHub repositories examined | 1,987 |
| README files scanned for links | 61 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,778 |
| YouTube searches (video descriptions and comments) | 0 |
|   videos examined | 0 |
|   videos relevant (bypass wording in title/description) | 0 |
|   links harvested | 0 |
|   videos with comments disabled or unavailable | 0 |
|   API quota units used (free tier: 10,000/day) | 0 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 7,609 |
|   name hits in the changes feed | 71 |
|   registry searches (seed words, learned words, maintainers) | 46 |
|   maintainer accounts expanded | 13 |
|   maintainer accounts skipped (company-sized, >100 packages) | 12 |
|   packages triaged (packument + file listing) | 9 |
|   rejected at triage: listed but no page-like file inside | 9 |
|   rejected at triage: pages only under test/example/docs | 0 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 0 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 0 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 37 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 0 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 1 |
| CDN owners expanded (repo listings) | 40 |
| CDN owner repositories listed | 1,298 |
| CDN entry files found in owner repos | 1,550 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 471 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 1 |
| Links examined by the filters | 52,076 |
|   dropped: allowlist | 15,504 |
|   dropped: known non-game service | 588 |
|   dropped: bare hosting-platform domain | 1 |
|   dropped: README link with no game/bypass hint | 21,175 |
|   dropped: CDN file that isn't a page (js/css/img) | 1 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 12 |
| urlscan.io searches (proxy framework files, page titles) | 5 |
|   urlscan.io results examined | 265 |
|   skipped as wildcard-DNS noise | 194 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 28 |
| Sites re-queued after a fingerprint upgrade | 0 |
| Links with a CDN path shape on unknown hosts | 0 |
| Unknown hosts tested for being a new CDN/mirror | 0 |
|   live checks on those hosts | 0 |
|   new CDNs/mirrors confirmed this run | 0 |
| Discovered sites held for review: top-ranked domain | 1 |
| Discovered sites held for review: established site, only a sub-page is a game | 0 |
| Discovered sites held for review: possible domain shadowing | 0 |
| Stalled bypass-list sites blocked as clones of known bypass pages | 1 |
| Stalled bypass-list sites blocked for impersonating a known service | 0 |
| Stalled bypass-list sites held for review (second signal) | 0 |
| List domains checked in DNS for dead-domain maintenance | 77 |
|   no answer / inconclusive (re-checked later) | 43 |
|   answered 'does not exist' (NXDOMAIN) | 18 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 206 |
|   failing, not yet dropped (need 3 checks over 14 days) | 43 |
|   came back to life and returned to the feed | 0 |
| Hostnames resolved for proxy-server detection | 1,112 |
|   servers excluded as shared hosting | 5 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 1 |
|   proxy server IPs held for review | 0 |
| Live checks performed this run | 451 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 63 |
| cdn | dead | 1 |
| cdn | game | 16 |
| cdn | loader | 29 |
| cdn | proxy | 8 |
| host | alive | 225 |
| host | dead | 41 |
| host | game | 44 |
| host | loader | 1 |
| host | proxy | 18 |
| url | alive | 4 |
| url | dead | 1 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 24,818 |
| `domains-priority.txt` entries | 24,818 |
| `urls.txt` entries | 10,234 |
| `proxyips.txt` entries (proxy server IPs) | 40 |
| CDN owners blocked at owner level | 76 |
| CDN repos blocked at repo level | 29 |
| npm packages blocked | 45 |
| Game engines blocked at owner level (learned + seeded) | 25 |
| CDN mirror hosts covered | 25 |
| Waiting for a human decision (`review/held.txt`) | 8 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 1,905 |
| cdn | dismissed | 58 |
| cdn | pending | 43 |
| cdn | rejected | 2,569 |
| host | confirmed | 1,962 |
| host | dismissed | 125 |
| host | pending | 182 |
| host | rejected | 7,605 |
| url | confirmed | 98 |
| url | pending | 4 |
| url | rejected | 62 |

## Lists

| List | Entries |
|---|---:|
| cascas2-classroom | 54 |
| cascas2-lite | 44 |
| cascas2-mega | 141 |
| game-proxy-gist | 393 |
| josuha-games | 13,130 |
| nuneze54-games | 2,588 |
