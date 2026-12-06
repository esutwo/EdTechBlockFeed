# Latest collector run

Run: 2026-12-06 05:02 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,350 |
| GitHub repository searches | 32 |
| GitHub repositories examined | 1,884 |
| README files scanned for links | 38 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,722 |
| YouTube searches (video descriptions and comments) | 29 |
|   videos examined | 33 |
|   videos relevant (bypass wording in title/description) | 33 |
|   links harvested | 47 |
|   videos with comments disabled or unavailable | 2 |
|   API quota units used (free tier: 10,000/day) | 2,934 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 6,948 |
|   name hits in the changes feed | 53 |
|   registry searches (seed words, learned words, maintainers) | 29 |
|   maintainer accounts expanded | 6 |
|   maintainer accounts skipped (company-sized, >100 packages) | 2 |
|   packages triaged (packument + file listing) | 12 |
|   rejected at triage: listed but no page-like file inside | 11 |
|   rejected at triage: pages only under test/example/docs | 1 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 0 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 0 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 28 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 0 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 1 |
| CDN owners expanded (repo listings) | 26 |
| CDN owner repositories listed | 621 |
| CDN entry files found in owner repos | 785 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 571 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 0 |
| Links examined by the filters | 16,906 |
|   dropped: allowlist | 3,886 |
|   dropped: known non-game service | 87 |
|   dropped: bare hosting-platform domain | 1 |
|   dropped: README link with no game/bypass hint | 3,611 |
|   dropped: CDN file that isn't a page (js/css/img) | 1 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 10 |
| urlscan.io searches (proxy framework files, page titles) | 5 |
|   urlscan.io results examined | 309 |
|   skipped as wildcard-DNS noise | 244 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 3 |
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
| List domains checked in DNS for dead-domain maintenance | 33 |
|   no answer / inconclusive (re-checked later) | 33 |
|   answered 'does not exist' (NXDOMAIN) | 0 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 0 |
|   failing, not yet dropped (need 3 checks over 14 days) | 207 |
|   came back to life and returned to the feed | 0 |
| Hostnames resolved for proxy-server detection | 7 |
|   servers excluded as shared hosting | 5 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 1 |
|   proxy server IPs held for review | 0 |
| Live checks performed this run | 36 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 5 |
| cdn | loader | 2 |
| host | alive | 5 |
| host | dead | 18 |
| host | game | 1 |
| host | proxy | 5 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 24,806 |
| `domains-priority.txt` entries | 24,806 |
| `urls.txt` entries | 7,762 |
| `proxyips.txt` entries (proxy server IPs) | 36 |
| CDN owners blocked at owner level | 74 |
| CDN repos blocked at repo level | 27 |
| npm packages blocked | 41 |
| Game engines blocked at owner level (learned + seeded) | 25 |
| CDN mirror hosts covered | 21 |
| Waiting for a human decision (`review/held.txt`) | 10 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 1,841 |
| cdn | dismissed | 50 |
| cdn | pending | 150 |
| cdn | rejected | 2,317 |
| host | confirmed | 1,654 |
| host | dismissed | 97 |
| host | pending | 110 |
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
