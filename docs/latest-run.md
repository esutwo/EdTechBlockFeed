# Latest collector run

Run: 2026-12-25 01:20 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,352 |
| GitHub repository searches | 34 |
| GitHub repositories examined | 2,106 |
| README files scanned for links | 39 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,895 |
| YouTube searches (video descriptions and comments) | 0 |
|   extra result pages fetched for full queries | 0 |
|   channels followed | 103 |
|   channel upload lists checked | 103 |
|   new videos found through followed channels | 16 |
|   videos examined | 16 |
|   videos relevant (bypass wording in title/description) | 6 |
|   videos re-read for links added after upload | 99 |
|   videos removed since they were first read | 6 |
|   links harvested | 10 |
|     from titles and descriptions | 10 |
|     from comments only | 0 |
|     added after the first read | 5 |
|   videos with comments disabled or unavailable | 8 |
|   API quota units used, searches excluded (10,000/day) | 207 |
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
| Certificate Transparency queries | 16 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 0 |
| CDN owners expanded (repo listings) | 40 |
| CDN owner repositories listed | 1,223 |
| CDN entry files found in owner repos | 1,425 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 587 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 0 |
| Links examined by the filters | 29,689 |
|   dropped: allowlist | 2,526 |
|   dropped: known non-game service | 96 |
|   dropped: bare hosting-platform domain | 2 |
|   dropped: README link with no game/bypass hint | 194 |
|   dropped: CDN file that isn't a page (js/css/img) | 1 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 4 |
| urlscan.io searches (proxy framework files, page titles) | 0 |
|   urlscan.io results examined | 0 |
|   skipped as wildcard-DNS noise | 0 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 153 |
| Sites re-queued after a fingerprint upgrade | 0 |
| Links with a CDN path shape on unknown hosts | 1 |
| Unknown hosts tested for being a new CDN/mirror | 0 |
|   live checks on those hosts | 0 |
|   new CDNs/mirrors confirmed this run | 0 |
| Discovered sites held for review: top-ranked domain | 0 |
| Discovered sites held for review: established site, only a sub-page is a game | 0 |
| Discovered sites held for review: possible domain shadowing | 0 |
| Stalled bypass-list sites blocked as clones of known bypass pages | 1 |
| Stalled bypass-list sites blocked for impersonating a known service | 0 |
| Stalled bypass-list sites held for review (second signal) | 0 |
| List domains checked in DNS for dead-domain maintenance | 2 |
|   no answer / inconclusive (re-checked later) | 2 |
|   answered 'does not exist' (NXDOMAIN) | 0 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 1 |
|   failing, not yet dropped (need 3 checks over 14 days) | 0 |
|   came back to life and returned to the feed | 0 |
| Held sites re-checked because the allowlist no longer covers them | 0 |
| Eval-first list sites not yet checked (backlog) | 0 |
| Eval-first list sites confirmed as bypass-corridor sites | 4 |
|   live sites that name themselves bypass sites (no page markers) | 0 |
|   left out as ordinary game sites (FortiGate Games category) | 0 |
| Hostnames resolved for proxy-server detection | 2,876 |
|   servers excluded as shared hosting | 19 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 3 |
|   proxy server IPs held for review | 1 |
| Live checks performed this run | 2,110 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 49 |
| cdn | dead | 17 |
| cdn | game | 297 |
| cdn | loader | 486 |
| cdn | proxy | 159 |
| host | alive | 762 |
| host | dead | 115 |
| host | game | 165 |
| host | loader | 14 |
| host | proxy | 29 |
| url | alive | 8 |
| url | game | 3 |
| url | loader | 6 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 8,896 |
| `domains-priority.txt` entries | 8,896 |
| `urls.txt` entries | 13,341 |
| `proxyips.txt` entries (proxy server IPs) | 59 |
| CDN owners blocked at owner level | 94 |
| CDN repos blocked at repo level | 30 |
| npm packages blocked | 47 |
| Game engines blocked at owner level (learned + seeded) | 31 |
| CDN mirror hosts covered | 28 |
| Waiting for a human decision (`review/held.txt`) | 20 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 2,307 |
| cdn | dismissed | 74 |
| cdn | pending | 12 |
| cdn | rejected | 3,140 |
| host | confirmed | 6,781 |
| host | dismissed | 256 |
| host | pending | 96 |
| host | rejected | 20,230 |
| url | confirmed | 100 |
| url | dismissed | 14 |
| url | pending | 3 |
| url | rejected | 102 |

## Lists

| List | Entries |
|---|---:|
| cascas2-classroom | 54 |
| cascas2-lite | 44 |
| cascas2-mega | 141 |
| game-proxy-gist | 393 |
| josuha-games | 13,130 |
| nuneze54-games | 2,590 |
