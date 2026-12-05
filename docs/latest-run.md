# Latest collector run

Run: 2026-12-05 13:01 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,350 |
| GitHub repository searches | 32 |
| GitHub repositories examined | 1,867 |
| README files scanned for links | 45 |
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
| npm registry: publishes scanned from the changes feed | 9,184 |
|   name hits in the changes feed | 109 |
|   registry searches (seed words, learned words, maintainers) | 21 |
|   maintainer accounts expanded | 0 |
|   maintainer accounts skipped (company-sized, >100 packages) | 0 |
|   packages triaged (packument + file listing) | 35 |
|   rejected at triage: listed but no page-like file inside | 19 |
|   rejected at triage: pages only under test/example/docs | 0 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 14 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 2 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 28 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 16 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 0 |
| CDN owners expanded (repo listings) | 3 |
| CDN owner repositories listed | 0 |
| CDN entry files found in owner repos | 0 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 471 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 1 |
| Links examined by the filters | 28,282 |
|   dropped: allowlist | 8,025 |
|   dropped: known non-game service | 175 |
|   dropped: bare hosting-platform domain | 1 |
|   dropped: README link with no game/bypass hint | 10,331 |
|   dropped: CDN file that isn't a page (js/css/img) | 1 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 10 |
| urlscan.io searches (proxy framework files, page titles) | 5 |
|   urlscan.io results examined | 313 |
|   skipped as wildcard-DNS noise | 249 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 1 |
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
|   failing, not yet dropped (need 3 checks over 14 days) | 208 |
|   came back to life and returned to the feed | 0 |
| Hostnames resolved for proxy-server detection | 4 |
|   servers excluded as shared hosting | 3 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 4 |
|   proxy server IPs held for review | 0 |
| Live checks performed this run | 12 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 2 |
| host | alive | 5 |
| host | dead | 1 |
| host | game | 2 |
| host | proxy | 2 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 24,788 |
| `domains-priority.txt` entries | 24,788 |
| `urls.txt` entries | 7,697 |
| `proxyips.txt` entries (proxy server IPs) | 36 |
| CDN owners blocked at owner level | 73 |
| CDN repos blocked at repo level | 27 |
| npm packages blocked | 40 |
| Game engines blocked at owner level (learned + seeded) | 25 |
| CDN mirror hosts covered | 21 |
| Waiting for a human decision (`review/held.txt`) | 8 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 1,822 |
| cdn | dismissed | 50 |
| cdn | pending | 158 |
| cdn | rejected | 2,275 |
| host | confirmed | 1,638 |
| host | dismissed | 97 |
| host | pending | 106 |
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
