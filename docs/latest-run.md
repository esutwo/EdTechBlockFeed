# Latest collector run

Run: 2026-12-05 03:05 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,350 |
| GitHub repository searches | 32 |
| GitHub repositories examined | 1,860 |
| README files scanned for links | 25 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,708 |
| YouTube searches (video descriptions and comments) | 29 |
|   videos examined | 53 |
|   videos relevant (bypass wording in title/description) | 53 |
|   links harvested | 192 |
|   videos with comments disabled or unavailable | 7 |
|   API quota units used (free tier: 10,000/day) | 2,955 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 5,347 |
|   name hits in the changes feed | 44 |
|   registry searches (seed words, learned words, maintainers) | 28 |
|   maintainer accounts expanded | 5 |
|   maintainer accounts skipped (company-sized, >100 packages) | 2 |
|   packages triaged (packument + file listing) | 11 |
|   rejected at triage: listed but no page-like file inside | 9 |
|   rejected at triage: pages only under test/example/docs | 0 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 2 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 0 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 27 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 0 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 1 |
| CDN owners expanded (repo listings) | 40 |
| CDN owner repositories listed | 1,060 |
| CDN entry files found in owner repos | 1,040 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 571 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 0 |
| Links examined by the filters | 20,505 |
|   dropped: allowlist | 4,518 |
|   dropped: known non-game service | 96 |
|   dropped: bare hosting-platform domain | 1 |
|   dropped: README link with no game/bypass hint | 5,806 |
|   dropped: CDN file that isn't a page (js/css/img) | 1 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 10 |
| urlscan.io searches (proxy framework files, page titles) | 5 |
|   urlscan.io results examined | 312 |
|   skipped as wildcard-DNS noise | 244 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 19 |
| Sites re-queued after a fingerprint upgrade | 0 |
| Links with a CDN path shape on unknown hosts | 0 |
| Unknown hosts tested for being a new CDN/mirror | 0 |
|   live checks on those hosts | 0 |
|   new CDNs/mirrors confirmed this run | 0 |
| Discovered sites held for review: top-ranked domain | 0 |
| Discovered sites held for review: established site, only a sub-page is a game | 0 |
| Discovered sites held for review: possible domain shadowing | 0 |
| Stalled bypass-list sites blocked as clones of known bypass pages | 5 |
| Stalled bypass-list sites blocked for impersonating a known service | 0 |
| Stalled bypass-list sites held for review (second signal) | 2 |
| List domains checked in DNS for dead-domain maintenance | 33 |
|   no answer / inconclusive (re-checked later) | 33 |
|   answered 'does not exist' (NXDOMAIN) | 0 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 0 |
|   failing, not yet dropped (need 3 checks over 14 days) | 208 |
|   came back to life and returned to the feed | 0 |
| Hostnames resolved for proxy-server detection | 27 |
|   servers excluded as shared hosting | 3 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 4 |
|   proxy server IPs held for review | 0 |
| Live checks performed this run | 107 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 10 |
| cdn | game | 5 |
| cdn | loader | 25 |
| host | alive | 21 |
| host | dead | 18 |
| host | game | 14 |
| host | loader | 5 |
| host | proxy | 6 |
| url | alive | 3 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 24,780 |
| `domains-priority.txt` entries | 24,780 |
| `urls.txt` entries | 7,821 |
| `proxyips.txt` entries (proxy server IPs) | 36 |
| CDN owners blocked at owner level | 71 |
| CDN repos blocked at repo level | 29 |
| npm packages blocked | 40 |
| Game engines blocked at owner level (learned + seeded) | 25 |
| CDN mirror hosts covered | 21 |
| Waiting for a human decision (`review/held.txt`) | 8 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 1,732 |
| cdn | dismissed | 50 |
| cdn | pending | 56 |
| cdn | rejected | 2,275 |
| host | confirmed | 1,632 |
| host | dismissed | 96 |
| host | pending | 84 |
| host | rejected | 7,173 |
| url | confirmed | 89 |
| url | pending | 5 |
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
