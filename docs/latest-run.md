# Latest collector run

Run: 2026-12-10 13:03 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,350 |
| GitHub repository searches | 32 |
| GitHub repositories examined | 1,948 |
| README files scanned for links | 49 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,744 |
| YouTube searches (video descriptions and comments) | 29 |
|   videos examined | 44 |
|   videos relevant (bypass wording in title/description) | 43 |
|   links harvested | 196 |
|   videos with comments disabled or unavailable | 6 |
|   API quota units used (free tier: 10,000/day) | 2,944 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 14,654 |
|   name hits in the changes feed | 124 |
|   registry searches (seed words, learned words, maintainers) | 21 |
|   maintainer accounts expanded | 0 |
|   maintainer accounts skipped (company-sized, >100 packages) | 0 |
|   packages triaged (packument + file listing) | 10 |
|   rejected at triage: listed but no page-like file inside | 7 |
|   rejected at triage: pages only under test/example/docs | 0 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 2 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 1 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 34 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 0 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 1 |
| CDN owners expanded (repo listings) | 3 |
| CDN owner repositories listed | 0 |
| CDN entry files found in owner repos | 0 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 571 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 0 |
| Links examined by the filters | 22,856 |
|   dropped: allowlist | 4,917 |
|   dropped: known non-game service | 134 |
|   dropped: bare hosting-platform domain | 2 |
|   dropped: README link with no game/bypass hint | 8,352 |
|   dropped: CDN file that isn't a page (js/css/img) | 4 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 10 |
| urlscan.io searches (proxy framework files, page titles) | 0 |
|   urlscan.io results examined | 0 |
|   skipped as wildcard-DNS noise | 0 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 7 |
| Sites re-queued after a fingerprint upgrade | 0 |
| Links with a CDN path shape on unknown hosts | 0 |
| Unknown hosts tested for being a new CDN/mirror | 0 |
|   live checks on those hosts | 0 |
|   new CDNs/mirrors confirmed this run | 0 |
| Discovered sites held for review: top-ranked domain | 0 |
| Discovered sites held for review: established site, only a sub-page is a game | 0 |
| Discovered sites held for review: possible domain shadowing | 0 |
| Stalled bypass-list sites blocked as clones of known bypass pages | 17 |
| Stalled bypass-list sites blocked for impersonating a known service | 1 |
| Stalled bypass-list sites held for review (second signal) | 2 |
| List domains checked in DNS for dead-domain maintenance | 43 |
|   no answer / inconclusive (re-checked later) | 43 |
|   answered 'does not exist' (NXDOMAIN) | 0 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 196 |
|   failing, not yet dropped (need 3 checks over 14 days) | 56 |
|   came back to life and returned to the feed | 0 |
| Hostnames resolved for proxy-server detection | 15 |
|   servers excluded as shared hosting | 6 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 1 |
|   proxy server IPs held for review | 0 |
| Live checks performed this run | 80 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 1 |
| cdn | loader | 1 |
| host | alive | 38 |
| host | dead | 11 |
| host | game | 7 |
| host | proxy | 7 |
| url | alive | 13 |
| url | game | 1 |
| url | proxy | 1 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 24,703 |
| `domains-priority.txt` entries | 24,703 |
| `urls.txt` entries | 10,116 |
| `proxyips.txt` entries (proxy server IPs) | 38 |
| CDN owners blocked at owner level | 76 |
| CDN repos blocked at repo level | 28 |
| npm packages blocked | 46 |
| Game engines blocked at owner level (learned + seeded) | 25 |
| CDN mirror hosts covered | 25 |
| Waiting for a human decision (`review/held.txt`) | 9 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 1,869 |
| cdn | dismissed | 56 |
| cdn | pending | 40 |
| cdn | rejected | 2,508 |
| host | confirmed | 1,848 |
| host | dismissed | 117 |
| host | pending | 86 |
| host | rejected | 7,439 |
| url | confirmed | 94 |
| url | pending | 18 |
| url | rejected | 43 |

## Lists

| List | Entries |
|---|---:|
| cascas2-classroom | 54 |
| cascas2-lite | 44 |
| cascas2-mega | 141 |
| game-proxy-gist | 393 |
| josuha-games | 13,130 |
| nuneze54-games | 2,588 |
