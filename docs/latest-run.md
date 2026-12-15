# Latest collector run

Run: 2026-12-15 09:10 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,350 |
| GitHub repository searches | 33 |
| GitHub repositories examined | 2,008 |
| README files scanned for links | 55 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,785 |
| YouTube searches (video descriptions and comments) | 23 |
|   extra result pages fetched for full queries | 0 |
|   channels followed | 12 |
|   channel upload lists checked | 12 |
|   new videos found through followed channels | 0 |
|   videos examined | 41 |
|   videos relevant (bypass wording in title/description) | 41 |
|   videos re-read for links added after upload | 0 |
|   videos removed since they were first read | 0 |
|   links harvested | 138 |
|     from titles and descriptions | 135 |
|     from comments only | 3 |
|     added after the first read | 0 |
|   videos with comments disabled or unavailable | 2 |
|   API quota units used, searches excluded (10,000/day) | 54 |
|   search calls so far today (100/day) | 23 |
|   searches left for a later run (daily search cap) | 0 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 14,065 |
|   name hits in the changes feed | 144 |
|   registry searches (seed words, learned words, maintainers) | 21 |
|   maintainer accounts expanded | 0 |
|   maintainer accounts skipped (company-sized, >100 packages) | 0 |
|   packages triaged (packument + file listing) | 40 |
|   rejected at triage: listed but no page-like file inside | 36 |
|   rejected at triage: pages only under test/example/docs | 0 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 4 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 0 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 37 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 16 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 0 |
| CDN owners expanded (repo listings) | 34 |
| CDN owner repositories listed | 839 |
| CDN entry files found in owner repos | 1,159 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 374 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 2 |
| Links examined by the filters | 25,460 |
|   dropped: allowlist | 5,633 |
|   dropped: known non-game service | 424 |
|   dropped: bare hosting-platform domain | 1 |
|   dropped: README link with no game/bypass hint | 8,441 |
|   dropped: CDN file that isn't a page (js/css/img) | 5 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 9 |
| urlscan.io searches (proxy framework files, page titles) | 5 |
|   urlscan.io results examined | 306 |
|   skipped as wildcard-DNS noise | 234 |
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
| Stalled bypass-list sites blocked as clones of known bypass pages | 8 |
| Stalled bypass-list sites blocked for impersonating a known service | 0 |
| Stalled bypass-list sites held for review (second signal) | 2 |
| List domains checked in DNS for dead-domain maintenance | 43 |
|   no answer / inconclusive (re-checked later) | 42 |
|   answered 'does not exist' (NXDOMAIN) | 1 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 204 |
|   failing, not yet dropped (need 3 checks over 14 days) | 44 |
|   came back to life and returned to the feed | 0 |
| Hostnames resolved for proxy-server detection | 36 |
|   servers excluded as shared hosting | 3 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 2 |
|   proxy server IPs held for review | 0 |
| Live checks performed this run | 90 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 6 |
| host | alive | 51 |
| host | dead | 14 |
| host | game | 9 |
| host | loader | 2 |
| host | proxy | 4 |
| url | alive | 3 |
| url | game | 1 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 25,075 |
| `domains-priority.txt` entries | 25,075 |
| `urls.txt` entries | 10,709 |
| `proxyips.txt` entries (proxy server IPs) | 42 |
| CDN owners blocked at owner level | 79 |
| CDN repos blocked at repo level | 30 |
| npm packages blocked | 44 |
| Game engines blocked at owner level (learned + seeded) | 29 |
| CDN mirror hosts covered | 25 |
| Waiting for a human decision (`review/held.txt`) | 4 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 1,951 |
| cdn | dismissed | 64 |
| cdn | pending | 49 |
| cdn | rejected | 2,640 |
| host | confirmed | 2,147 |
| host | dismissed | 133 |
| host | pending | 285 |
| host | rejected | 7,827 |
| url | confirmed | 102 |
| url | pending | 7 |
| url | rejected | 66 |

## Lists

| List | Entries |
|---|---:|
| cascas2-classroom | 54 |
| cascas2-lite | 44 |
| cascas2-mega | 141 |
| game-proxy-gist | 393 |
| josuha-games | 13,130 |
| nuneze54-games | 2,588 |
