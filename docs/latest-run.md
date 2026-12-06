# Latest collector run

Run: 2026-12-06 01:04 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,350 |
| GitHub repository searches | 32 |
| GitHub repositories examined | 1,877 |
| README files scanned for links | 46 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,722 |
| YouTube searches (video descriptions and comments) | 0 |
|   videos examined | 0 |
|   videos relevant (bypass wording in title/description) | 0 |
|   links harvested | 0 |
|   videos with comments disabled or unavailable | 0 |
|   API quota units used (free tier: 10,000/day) | 0 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 7,205 |
|   name hits in the changes feed | 59 |
|   registry searches (seed words, learned words, maintainers) | 46 |
|   maintainer accounts expanded | 13 |
|   maintainer accounts skipped (company-sized, >100 packages) | 12 |
|   packages triaged (packument + file listing) | 12 |
|   rejected at triage: listed but no page-like file inside | 9 |
|   rejected at triage: pages only under test/example/docs | 0 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 1 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 2 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 28 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 0 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 1 |
| CDN owners expanded (repo listings) | 40 |
| CDN owner repositories listed | 1,273 |
| CDN entry files found in owner repos | 1,515 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 571 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 0 |
| Links examined by the filters | 38,621 |
|   dropped: allowlist | 14,979 |
|   dropped: known non-game service | 192 |
|   dropped: bare hosting-platform domain | 1 |
|   dropped: README link with no game/bypass hint | 11,535 |
|   dropped: CDN file that isn't a page (js/css/img) | 2 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 11 |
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
| Discovered sites held for review: possible domain shadowing | 1 |
| Stalled bypass-list sites blocked as clones of known bypass pages | 0 |
| Stalled bypass-list sites blocked for impersonating a known service | 0 |
| Stalled bypass-list sites held for review (second signal) | 0 |
| List domains checked in DNS for dead-domain maintenance | 223 |
|   no answer / inconclusive (re-checked later) | 33 |
|   answered 'does not exist' (NXDOMAIN) | 189 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 0 |
|   failing, not yet dropped (need 3 checks over 14 days) | 207 |
|   came back to life and returned to the feed | 0 |
| Hostnames resolved for proxy-server detection | 953 |
|   servers excluded as shared hosting | 3 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 1 |
|   proxy server IPs held for review | 0 |
| Live checks performed this run | 332 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 161 |
| cdn | game | 1 |
| cdn | loader | 2 |
| host | alive | 86 |
| host | dead | 54 |
| host | game | 18 |
| host | proxy | 5 |
| url | alive | 5 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 24,799 |
| `domains-priority.txt` entries | 24,799 |
| `urls.txt` entries | 7,793 |
| `proxyips.txt` entries (proxy server IPs) | 36 |
| CDN owners blocked at owner level | 73 |
| CDN repos blocked at repo level | 28 |
| npm packages blocked | 41 |
| Game engines blocked at owner level (learned + seeded) | 25 |
| CDN mirror hosts covered | 21 |
| Waiting for a human decision (`review/held.txt`) | 10 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 1,824 |
| cdn | dismissed | 50 |
| cdn | pending | 119 |
| cdn | rejected | 2,317 |
| host | confirmed | 1,648 |
| host | dismissed | 97 |
| host | pending | 86 |
| host | rejected | 7,218 |
| url | confirmed | 89 |
| url | pending | 3 |
| url | rejected | 29 |

## Lists

| List | Entries |
|---|---:|
| cascas2-classroom | 54 |
| cascas2-lite | 44 |
| cascas2-mega | 141 |
| game-proxy-gist | 393 |
| josuha-games | 13,130 |
| nuneze54-games | 2,588 |
