# Latest collector run

Run: 2026-12-16 17:02 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,352 |
| GitHub repository searches | 30 |
| GitHub repositories examined | 1,816 |
| README files scanned for links | 39 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,819 |
| YouTube searches (video descriptions and comments) | 25 |
|   extra result pages fetched for full queries | 0 |
|   channels followed | 37 |
|   channel upload lists checked | 37 |
|   new videos found through followed channels | 1 |
|   videos examined | 17 |
|   videos relevant (bypass wording in title/description) | 16 |
|   videos re-read for links added after upload | 0 |
|   videos removed since they were first read | 0 |
|   links harvested | 75 |
|     from titles and descriptions | 73 |
|     from comments only | 2 |
|     added after the first read | 0 |
|   videos with comments disabled or unavailable | 3 |
|   API quota units used, searches excluded (10,000/day) | 54 |
|   search calls so far today (100/day) | 25 |
|   searches left for a later run (daily search cap) | 0 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 0 |
|   name hits in the changes feed | 0 |
|   registry searches (seed words, learned words, maintainers) | 0 |
|   maintainer accounts expanded | 0 |
|   maintainer accounts skipped (company-sized, >100 packages) | 0 |
|   packages triaged (packument + file listing) | 0 |
|   rejected at triage: listed but no page-like file inside | 0 |
|   rejected at triage: pages only under test/example/docs | 0 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 0 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 0 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 0 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 0 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 1 |
| CDN owners expanded (repo listings) | 3 |
| CDN owner repositories listed | 0 |
| CDN entry files found in owner repos | 0 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 474 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 1 |
| Links examined by the filters | 33,949 |
|   dropped: allowlist | 2,837 |
|   dropped: known non-game service | 728 |
|   dropped: bare hosting-platform domain | 2 |
|   dropped: README link with no game/bypass hint | 4,487 |
|   dropped: CDN file that isn't a page (js/css/img) | 1 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 10 |
| urlscan.io searches (proxy framework files, page titles) | 0 |
|   urlscan.io results examined | 0 |
|   skipped as wildcard-DNS noise | 0 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 3 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 4 |
| Sites re-queued after a fingerprint upgrade | 0 |
| Links with a CDN path shape on unknown hosts | 3 |
| Unknown hosts tested for being a new CDN/mirror | 3 |
|   live checks on those hosts | 0 |
|   new CDNs/mirrors confirmed this run | 0 |
| Discovered sites held for review: top-ranked domain | 1 |
| Discovered sites held for review: established site, only a sub-page is a game | 0 |
| Discovered sites held for review: possible domain shadowing | 0 |
| Stalled bypass-list sites blocked as clones of known bypass pages | 4 |
| Stalled bypass-list sites blocked for impersonating a known service | 0 |
| Stalled bypass-list sites held for review (second signal) | 0 |
| List domains checked in DNS for dead-domain maintenance | 23 |
|   no answer / inconclusive (re-checked later) | 23 |
|   answered 'does not exist' (NXDOMAIN) | 0 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 43 |
|   failing, not yet dropped (need 3 checks over 14 days) | 39 |
|   came back to life and returned to the feed | 0 |
| Held sites re-checked because the allowlist no longer covers them | 0 |
| Eval-first list sites not yet checked (backlog) | 3,771 |
| Eval-first list sites confirmed as bypass-corridor sites | 249 |
|   live sites that name themselves bypass sites (no page markers) | 11 |
|   left out as ordinary game sites (FortiGate Games category) | 161 |
| Hostnames resolved for proxy-server detection | 69 |
|   servers excluded as shared hosting | 42 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 6 |
|   proxy server IPs held for review | 2 |
| Live checks performed this run | 920 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | loader | 9 |
| host | alive | 323 |
| host | dead | 174 |
| host | game | 408 |
| host | loader | 2 |
| host | proxy | 4 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 22,967 |
| `domains-priority.txt` entries | 22,967 |
| `urls.txt` entries | 10,830 |
| `proxyips.txt` entries (proxy server IPs) | 49 |
| CDN owners blocked at owner level | 82 |
| CDN repos blocked at repo level | 30 |
| npm packages blocked | 44 |
| Game engines blocked at owner level (learned + seeded) | 29 |
| CDN mirror hosts covered | 25 |
| Waiting for a human decision (`review/held.txt`) | 14 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 2,051 |
| cdn | dismissed | 64 |
| cdn | pending | 220 |
| cdn | rejected | 2,663 |
| host | confirmed | 5,196 |
| host | dismissed | 126 |
| host | new | 2,871 |
| host | pending | 6,641 |
| host | rejected | 10,763 |
| url | confirmed | 106 |
| url | pending | 13 |
| url | rejected | 70 |

## Lists

| List | Entries |
|---|---:|
| cascas2-classroom | 54 |
| cascas2-lite | 44 |
| cascas2-mega | 141 |
| game-proxy-gist | 393 |
| josuha-games | 13,130 |
| nuneze54-games | 2,590 |
