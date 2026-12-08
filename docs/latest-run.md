# Latest collector run

Run: 2026-12-08 09:05 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,350 |
| GitHub repository searches | 32 |
| GitHub repositories examined | 1,917 |
| README files scanned for links | 48 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,743 |
| YouTube searches (video descriptions and comments) | 29 |
|   videos examined | 54 |
|   videos relevant (bypass wording in title/description) | 53 |
|   links harvested | 182 |
|   videos with comments disabled or unavailable | 5 |
|   API quota units used (free tier: 10,000/day) | 2,955 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 11,908 |
|   name hits in the changes feed | 113 |
|   registry searches (seed words, learned words, maintainers) | 22 |
|   maintainer accounts expanded | 1 |
|   maintainer accounts skipped (company-sized, >100 packages) | 0 |
|   packages triaged (packument + file listing) | 17 |
|   rejected at triage: listed but no page-like file inside | 15 |
|   rejected at triage: pages only under test/example/docs | 0 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 1 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 1 |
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
| Links examined by the filters | 24,908 |
|   dropped: allowlist | 5,768 |
|   dropped: known non-game service | 762 |
|   dropped: bare hosting-platform domain | 1 |
|   dropped: README link with no game/bypass hint | 8,671 |
|   dropped: CDN file that isn't a page (js/css/img) | 3 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 10 |
| urlscan.io searches (proxy framework files, page titles) | 0 |
|   urlscan.io results examined | 0 |
|   skipped as wildcard-DNS noise | 0 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 11 |
| Sites re-queued after a fingerprint upgrade | 0 |
| Links with a CDN path shape on unknown hosts | 0 |
| Unknown hosts tested for being a new CDN/mirror | 0 |
|   live checks on those hosts | 0 |
|   new CDNs/mirrors confirmed this run | 0 |
| Discovered sites held for review: top-ranked domain | 0 |
| Discovered sites held for review: established site, only a sub-page is a game | 0 |
| Discovered sites held for review: possible domain shadowing | 0 |
| Stalled bypass-list sites blocked as clones of known bypass pages | 6 |
| Stalled bypass-list sites blocked for impersonating a known service | 0 |
| Stalled bypass-list sites held for review (second signal) | 4 |
| List domains checked in DNS for dead-domain maintenance | 42 |
|   no answer / inconclusive (re-checked later) | 42 |
|   answered 'does not exist' (NXDOMAIN) | 0 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 179 |
|   failing, not yet dropped (need 3 checks over 14 days) | 66 |
|   came back to life and returned to the feed | 0 |
| Hostnames resolved for proxy-server detection | 20 |
|   servers excluded as shared hosting | 17 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 0 |
|   proxy server IPs held for review | 0 |
| Live checks performed this run | 65 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 2 |
| cdn | dead | 1 |
| cdn | loader | 1 |
| host | alive | 19 |
| host | dead | 12 |
| host | game | 5 |
| host | loader | 3 |
| host | proxy | 9 |
| url | alive | 10 |
| url | loader | 3 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 24,618 |
| `domains-priority.txt` entries | 24,618 |
| `urls.txt` entries | 9,460 |
| `proxyips.txt` entries (proxy server IPs) | 37 |
| CDN owners blocked at owner level | 75 |
| CDN repos blocked at repo level | 27 |
| npm packages blocked | 46 |
| Game engines blocked at owner level (learned + seeded) | 25 |
| CDN mirror hosts covered | 24 |
| Waiting for a human decision (`review/held.txt`) | 8 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 1,858 |
| cdn | dismissed | 55 |
| cdn | pending | 15 |
| cdn | rejected | 2,490 |
| host | confirmed | 1,734 |
| host | dismissed | 107 |
| host | pending | 71 |
| host | rejected | 7,359 |
| url | confirmed | 92 |
| url | pending | 11 |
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
