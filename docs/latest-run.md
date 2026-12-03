# Latest collector run

Run: 2026-12-03 02:25 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,350 |
| GitHub repository searches | 31 |
| GitHub repositories examined | 1,847 |
| README files scanned for links | 37 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,698 |
| YouTube searches (video descriptions and comments) | 0 |
|   videos examined | 0 |
|   videos relevant (bypass wording in title/description) | 0 |
|   links harvested | 0 |
|   videos with comments disabled or unavailable | 0 |
|   API quota units used (free tier: 10,000/day) | 0 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 0 |
|   name hits in the changes feed | 0 |
|   registry searches (seed words, learned words, maintainers) | 24 |
|   maintainer accounts expanded | 0 |
|   packages triaged (packument + file listing) | 300 |
|   candidates handed to the fingerprint | 181 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 25 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 16 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 0 |
| CDN owners expanded (repo listings) | 40 |
| CDN owner repositories listed | 1,248 |
| CDN entry files found in owner repos | 1,345 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 470 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 1 |
| Links examined by the filters | 36,316 |
|   dropped: allowlist | 14,507 |
|   dropped: known non-game service | 137 |
|   dropped: bare hosting-platform domain | 1 |
|   dropped: README link with no game/bypass hint | 8,784 |
|   dropped: CDN file that isn't a page (js/css/img) | 10 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 12 |
| urlscan.io searches (proxy framework files, page titles) | 0 |
|   urlscan.io results examined | 0 |
|   skipped as wildcard-DNS noise | 0 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 105 |
| Sites re-queued after a fingerprint upgrade | 0 |
| Links with a CDN path shape on unknown hosts | 0 |
| Unknown hosts tested for being a new CDN/mirror | 0 |
|   live checks on those hosts | 0 |
|   new CDNs/mirrors confirmed this run | 0 |
| Discovered sites held for review: top-ranked domain | 0 |
| Discovered sites held for review: established site, only a sub-page is a game | 1 |
| Discovered sites held for review: possible domain shadowing | 1 |
| Stalled bypass-list sites blocked as clones of known bypass pages | 0 |
| Stalled bypass-list sites blocked for impersonating a known service | 0 |
| Stalled bypass-list sites held for review (second signal) | 0 |
| List domains checked in DNS for dead-domain maintenance | 226 |
|   no answer / inconclusive (re-checked later) | 34 |
|   answered 'does not exist' (NXDOMAIN) | 190 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 0 |
|   failing, not yet dropped (need 3 checks over 14 days) | 208 |
|   came back to life and returned to the feed | 0 |
| Hostnames resolved for proxy-server detection | 952 |
|   servers excluded as shared hosting | 22 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 0 |
|   proxy server IPs held for review | 1 |
| Live checks performed this run | 1,954 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 81 |
| cdn | dead | 159 |
| cdn | game | 119 |
| cdn | loader | 371 |
| cdn | proxy | 132 |
| host | alive | 209 |
| host | dead | 121 |
| host | game | 601 |
| host | loader | 15 |
| host | proxy | 77 |
| url | alive | 47 |
| url | dead | 2 |
| url | game | 18 |
| url | loader | 2 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 24,706 |
| `domains-priority.txt` entries | 24,706 |
| `urls.txt` entries | 6,660 |
| `proxyips.txt` entries (proxy server IPs) | 34 |
| CDN owners blocked at owner level | 70 |
| CDN repos blocked at repo level | 26 |
| npm packages blocked | 14 |
| Game engines blocked at owner level (learned + seeded) | 21 |
| CDN mirror hosts covered | 21 |
| Waiting for a human decision (`review/held.txt`) | 15 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 1,698 |
| cdn | dismissed | 20 |
| cdn | pending | 218 |
| cdn | rejected | 2,028 |
| host | confirmed | 1,562 |
| host | dismissed | 82 |
| host | pending | 202 |
| host | rejected | 6,953 |
| url | confirmed | 87 |
| url | pending | 18 |
| url | rejected | 9 |

## Lists

| List | Entries |
|---|---:|
| cascas2-classroom | 54 |
| cascas2-lite | 44 |
| cascas2-mega | 141 |
| game-proxy-gist | 393 |
| josuha-games | 13,130 |
| nuneze54-games | 2,588 |
