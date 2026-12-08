# Latest collector run

Run: 2026-12-08 01:10 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,350 |
| GitHub repository searches | 32 |
| GitHub repositories examined | 1,912 |
| README files scanned for links | 52 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,743 |
| YouTube searches (video descriptions and comments) | 0 |
|   videos examined | 0 |
|   videos relevant (bypass wording in title/description) | 0 |
|   links harvested | 0 |
|   videos with comments disabled or unavailable | 0 |
|   API quota units used (free tier: 10,000/day) | 0 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 11,261 |
|   name hits in the changes feed | 73 |
|   registry searches (seed words, learned words, maintainers) | 46 |
|   maintainer accounts expanded | 13 |
|   maintainer accounts skipped (company-sized, >100 packages) | 12 |
|   packages triaged (packument + file listing) | 27 |
|   rejected at triage: listed but no page-like file inside | 15 |
|   rejected at triage: pages only under test/example/docs | 0 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 11 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 0 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 28 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 0 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 1 |
| CDN owners expanded (repo listings) | 40 |
| CDN owner repositories listed | 1,274 |
| CDN entry files found in owner repos | 1,515 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 571 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 0 |
| Links examined by the filters | 32,378 |
|   dropped: allowlist | 14,188 |
|   dropped: known non-game service | 166 |
|   dropped: bare hosting-platform domain | 1 |
|   dropped: README link with no game/bypass hint | 7,385 |
|   dropped: CDN file that isn't a page (js/css/img) | 6 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 11 |
| urlscan.io searches (proxy framework files, page titles) | 0 |
|   urlscan.io results examined | 0 |
|   skipped as wildcard-DNS noise | 0 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 58 |
| Sites re-queued after a fingerprint upgrade | 0 |
| Links with a CDN path shape on unknown hosts | 2 |
| Unknown hosts tested for being a new CDN/mirror | 2 |
|   live checks on those hosts | 2 |
|   new CDNs/mirrors confirmed this run | 0 |
| Discovered sites held for review: top-ranked domain | 0 |
| Discovered sites held for review: established site, only a sub-page is a game | 0 |
| Discovered sites held for review: possible domain shadowing | 1 |
| Stalled bypass-list sites blocked as clones of known bypass pages | 0 |
| Stalled bypass-list sites blocked for impersonating a known service | 0 |
| Stalled bypass-list sites held for review (second signal) | 0 |
| List domains checked in DNS for dead-domain maintenance | 6,000 |
|   no answer / inconclusive (re-checked later) | 135 |
|   answered 'does not exist' (NXDOMAIN) | 19 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 179 |
|   failing, not yet dropped (need 3 checks over 14 days) | 47 |
|   came back to life and returned to the feed | 0 |
| Hostnames resolved for proxy-server detection | 986 |
|   servers excluded as shared hosting | 3 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 0 |
|   proxy server IPs held for review | 0 |
| Live checks performed this run | 264 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 70 |
| cdn | dead | 2 |
| cdn | loader | 5 |
| host | alive | 99 |
| host | dead | 31 |
| host | game | 28 |
| host | proxy | 27 |
| url | alive | 1 |
| url | game | 1 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 24,587 |
| `domains-priority.txt` entries | 24,587 |
| `urls.txt` entries | 9,417 |
| `proxyips.txt` entries (proxy server IPs) | 36 |
| CDN owners blocked at owner level | 75 |
| CDN repos blocked at repo level | 27 |
| npm packages blocked | 45 |
| Game engines blocked at owner level (learned + seeded) | 25 |
| CDN mirror hosts covered | 24 |
| Waiting for a human decision (`review/held.txt`) | 4 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 1,856 |
| cdn | dismissed | 55 |
| cdn | pending | 12 |
| cdn | rejected | 2,490 |
| host | confirmed | 1,704 |
| host | dismissed | 107 |
| host | pending | 41 |
| host | rejected | 7,359 |
| url | confirmed | 89 |
| url | pending | 1 |
| url | rejected | 32 |

## Lists

| List | Entries |
|---|---:|
| cascas2-classroom | 54 |
| cascas2-lite | 44 |
| cascas2-mega | 141 |
| game-proxy-gist | 393 |
| josuha-games | 13,130 |
| nuneze54-games | 2,588 |
