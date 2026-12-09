# Latest collector run

Run: 2026-12-09 09:00 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,350 |
| GitHub repository searches | 33 |
| GitHub repositories examined | 1,939 |
| README files scanned for links | 47 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,743 |
| YouTube searches (video descriptions and comments) | 29 |
|   videos examined | 29 |
|   videos relevant (bypass wording in title/description) | 29 |
|   links harvested | 139 |
|   videos with comments disabled or unavailable | 6 |
|   API quota units used (free tier: 10,000/day) | 2,930 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 11,963 |
|   name hits in the changes feed | 116 |
|   registry searches (seed words, learned words, maintainers) | 31 |
|   maintainer accounts expanded | 8 |
|   maintainer accounts skipped (company-sized, >100 packages) | 2 |
|   packages triaged (packument + file listing) | 34 |
|   rejected at triage: listed but no page-like file inside | 27 |
|   rejected at triage: pages only under test/example/docs | 0 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 7 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 0 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 33 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 0 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 1 |
| CDN owners expanded (repo listings) | 27 |
| CDN owner repositories listed | 691 |
| CDN entry files found in owner repos | 859 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 571 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 0 |
| Links examined by the filters | 17,064 |
|   dropped: allowlist | 2,801 |
|   dropped: known non-game service | 601 |
|   dropped: bare hosting-platform domain | 2 |
|   dropped: README link with no game/bypass hint | 4,012 |
|   dropped: CDN file that isn't a page (js/css/img) | 3 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 10 |
| urlscan.io searches (proxy framework files, page titles) | 5 |
|   urlscan.io results examined | 307 |
|   skipped as wildcard-DNS noise | 249 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 16 |
| Sites re-queued after a fingerprint upgrade | 0 |
| Links with a CDN path shape on unknown hosts | 0 |
| Unknown hosts tested for being a new CDN/mirror | 0 |
|   live checks on those hosts | 0 |
|   new CDNs/mirrors confirmed this run | 0 |
| Discovered sites held for review: top-ranked domain | 0 |
| Discovered sites held for review: established site, only a sub-page is a game | 0 |
| Discovered sites held for review: possible domain shadowing | 0 |
| Stalled bypass-list sites blocked as clones of known bypass pages | 12 |
| Stalled bypass-list sites blocked for impersonating a known service | 0 |
| Stalled bypass-list sites held for review (second signal) | 1 |
| List domains checked in DNS for dead-domain maintenance | 43 |
|   no answer / inconclusive (re-checked later) | 43 |
|   answered 'does not exist' (NXDOMAIN) | 0 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 197 |
|   failing, not yet dropped (need 3 checks over 14 days) | 56 |
|   came back to life and returned to the feed | 0 |
| Hostnames resolved for proxy-server detection | 22 |
|   servers excluded as shared hosting | 12 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 2 |
|   proxy server IPs held for review | 0 |
| Live checks performed this run | 69 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | loader | 3 |
| host | alive | 30 |
| host | dead | 5 |
| host | game | 18 |
| host | loader | 2 |
| host | proxy | 6 |
| url | alive | 5 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 24,648 |
| `domains-priority.txt` entries | 24,648 |
| `urls.txt` entries | 9,958 |
| `proxyips.txt` entries (proxy server IPs) | 37 |
| CDN owners blocked at owner level | 75 |
| CDN repos blocked at repo level | 27 |
| npm packages blocked | 46 |
| Game engines blocked at owner level (learned + seeded) | 25 |
| CDN mirror hosts covered | 25 |
| Waiting for a human decision (`review/held.txt`) | 3 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 1,861 |
| cdn | dismissed | 56 |
| cdn | pending | 22 |
| cdn | rejected | 2,502 |
| host | confirmed | 1,792 |
| host | dismissed | 114 |
| host | pending | 75 |
| host | rejected | 7,394 |
| url | confirmed | 92 |
| url | pending | 15 |
| url | rejected | 33 |

## Lists

| List | Entries |
|---|---:|
| cascas2-classroom | 54 |
| cascas2-lite | 44 |
| cascas2-mega | 141 |
| game-proxy-gist | 393 |
| josuha-games | 13,130 |
| nuneze54-games | 2,588 |
