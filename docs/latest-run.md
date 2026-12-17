# Latest collector run

Run: 2026-12-17 13:06 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,352 |
| GitHub repository searches | 33 |
| GitHub repositories examined | 2,040 |
| README files scanned for links | 53 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,819 |
| YouTube searches (video descriptions and comments) | 0 |
|   extra result pages fetched for full queries | 0 |
|   channels followed | 49 |
|   channel upload lists checked | 49 |
|   new videos found through followed channels | 16 |
|   videos examined | 16 |
|   videos relevant (bypass wording in title/description) | 8 |
|   videos re-read for links added after upload | 78 |
|   videos removed since they were first read | 0 |
|   links harvested | 185 |
|     from titles and descriptions | 185 |
|     from comments only | 0 |
|     added after the first read | 119 |
|   videos with comments disabled or unavailable | 5 |
|   API quota units used, searches excluded (10,000/day) | 136 |
|   search calls so far today (100/day) | 0 |
|   searches left for a later run (daily search cap) | 0 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 19,242 |
|   name hits in the changes feed | 302 |
|   registry searches (seed words, learned words, maintainers) | 21 |
|   maintainer accounts expanded | 0 |
|   maintainer accounts skipped (company-sized, >100 packages) | 0 |
|   packages triaged (packument + file listing) | 99 |
|   rejected at triage: listed but no page-like file inside | 94 |
|   rejected at triage: pages only under test/example/docs | 2 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 1 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 2 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 37 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 16 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 0 |
| CDN owners expanded (repo listings) | 3 |
| CDN owner repositories listed | 0 |
| CDN entry files found in owner repos | 0 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 479 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 1 |
| Links examined by the filters | 44,366 |
|   dropped: allowlist | 6,020 |
|   dropped: known non-game service | 472 |
|   dropped: bare hosting-platform domain | 2 |
|   dropped: README link with no game/bypass hint | 11,097 |
|   dropped: CDN file that isn't a page (js/css/img) | 1 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 10 |
| urlscan.io searches (proxy framework files, page titles) | 5 |
|   urlscan.io results examined | 306 |
|   skipped as wildcard-DNS noise | 249 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 97 |
| Sites re-queued after a fingerprint upgrade | 0 |
| Links with a CDN path shape on unknown hosts | 5 |
| Unknown hosts tested for being a new CDN/mirror | 4 |
|   live checks on those hosts | 0 |
|   new CDNs/mirrors confirmed this run | 0 |
| Discovered sites held for review: top-ranked domain | 0 |
| Discovered sites held for review: established site, only a sub-page is a game | 0 |
| Discovered sites held for review: possible domain shadowing | 0 |
| Stalled bypass-list sites blocked as clones of known bypass pages | 12 |
| Stalled bypass-list sites blocked for impersonating a known service | 0 |
| Stalled bypass-list sites held for review (second signal) | 5 |
| List domains checked in DNS for dead-domain maintenance | 2 |
|   no answer / inconclusive (re-checked later) | 2 |
|   answered 'does not exist' (NXDOMAIN) | 0 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 1 |
|   failing, not yet dropped (need 3 checks over 14 days) | 0 |
|   came back to life and returned to the feed | 0 |
| Held sites re-checked because the allowlist no longer covers them | 0 |
| Eval-first list sites not yet checked (backlog) | 0 |
| Eval-first list sites confirmed as bypass-corridor sites | 2 |
|   live sites that name themselves bypass sites (no page markers) | 0 |
|   left out as ordinary game sites (FortiGate Games category) | 0 |
| Hostnames resolved for proxy-server detection | 43 |
|   servers excluded as shared hosting | 32 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 6 |
|   proxy server IPs held for review | 1 |
| Live checks performed this run | 694 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 2 |
| cdn | game | 1 |
| cdn | loader | 1 |
| host | alive | 61 |
| host | dead | 131 |
| host | game | 347 |
| host | loader | 13 |
| host | proxy | 85 |
| url | alive | 33 |
| url | dead | 1 |
| url | game | 16 |
| url | loader | 2 |
| url | proxy | 1 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 8,249 |
| `domains-priority.txt` entries | 8,249 |
| `urls.txt` entries | 10,989 |
| `proxyips.txt` entries (proxy server IPs) | 52 |
| CDN owners blocked at owner level | 86 |
| CDN repos blocked at repo level | 29 |
| npm packages blocked | 45 |
| Game engines blocked at owner level (learned + seeded) | 29 |
| CDN mirror hosts covered | 25 |
| Waiting for a human decision (`review/held.txt`) | 23 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 2,098 |
| cdn | dismissed | 64 |
| cdn | pending | 80 |
| cdn | rejected | 2,855 |
| host | confirmed | 6,327 |
| host | dismissed | 126 |
| host | pending | 5,176 |
| host | rejected | 14,226 |
| url | confirmed | 106 |
| url | pending | 4 |
| url | rejected | 82 |

## Lists

| List | Entries |
|---|---:|
| cascas2-classroom | 54 |
| cascas2-lite | 44 |
| cascas2-mega | 141 |
| game-proxy-gist | 393 |
| josuha-games | 13,130 |
| nuneze54-games | 2,590 |
