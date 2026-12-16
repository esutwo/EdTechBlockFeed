# Latest collector run

Run: 2026-12-16 01:08 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,352 |
| GitHub repository searches | 33 |
| GitHub repositories examined | 2,018 |
| README files scanned for links | 62 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,790 |
| YouTube searches (video descriptions and comments) | 0 |
|   extra result pages fetched for full queries | 0 |
|   channels followed | 31 |
|   channel upload lists checked | 31 |
|   new videos found through followed channels | 1 |
|   videos examined | 1 |
|   videos relevant (bypass wording in title/description) | 0 |
|   videos re-read for links added after upload | 0 |
|   videos removed since they were first read | 0 |
|   links harvested | 0 |
|     from titles and descriptions | 0 |
|     from comments only | 0 |
|     added after the first read | 0 |
|   videos with comments disabled or unavailable | 0 |
|   API quota units used, searches excluded (10,000/day) | 32 |
|   search calls so far today (100/day) | 49 |
|   searches left for a later run (daily search cap) | 0 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 11,968 |
|   name hits in the changes feed | 133 |
|   registry searches (seed words, learned words, maintainers) | 46 |
|   maintainer accounts expanded | 13 |
|   maintainer accounts skipped (company-sized, >100 packages) | 12 |
|   packages triaged (packument + file listing) | 29 |
|   rejected at triage: listed but no page-like file inside | 26 |
|   rejected at triage: pages only under test/example/docs | 1 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 1 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 1 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 37 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 0 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 1 |
| CDN owners expanded (repo listings) | 40 |
| CDN owner repositories listed | 1,289 |
| CDN entry files found in owner repos | 1,560 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 474 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 1 |
| Links examined by the filters | 52,590 |
|   dropped: allowlist | 8,296 |
|   dropped: known non-game service | 293 |
|   dropped: bare hosting-platform domain | 2 |
|   dropped: README link with no game/bypass hint | 14,510 |
|   dropped: CDN file that isn't a page (js/css/img) | 1 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 12 |
| urlscan.io searches (proxy framework files, page titles) | 0 |
|   urlscan.io results examined | 0 |
|   skipped as wildcard-DNS noise | 0 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 31 |
| Sites re-queued after a fingerprint upgrade | 0 |
| Links with a CDN path shape on unknown hosts | 0 |
| Unknown hosts tested for being a new CDN/mirror | 0 |
|   live checks on those hosts | 0 |
|   new CDNs/mirrors confirmed this run | 0 |
| Discovered sites held for review: top-ranked domain | 6 |
| Discovered sites held for review: established site, only a sub-page is a game | 0 |
| Discovered sites held for review: possible domain shadowing | 0 |
| Stalled bypass-list sites blocked as clones of known bypass pages | 0 |
| Stalled bypass-list sites blocked for impersonating a known service | 0 |
| Stalled bypass-list sites held for review (second signal) | 0 |
| List domains checked in DNS for dead-domain maintenance | 27 |
|   no answer / inconclusive (re-checked later) | 24 |
|   answered 'does not exist' (NXDOMAIN) | 3 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 43 |
|   failing, not yet dropped (need 3 checks over 14 days) | 39 |
|   came back to life and returned to the feed | 0 |
| Held sites re-checked because the allowlist no longer covers them | 0 |
| Eval-first list sites not yet checked (backlog) | 10,076 |
| Eval-first list sites confirmed as bypass-corridor sites | 286 |
|   live sites that name themselves bypass sites (no page markers) | 5 |
|   left out as ordinary game sites (FortiGate Games category) | 190 |
| Hostnames resolved for proxy-server detection | 1,738 |
|   servers excluded as shared hosting | 33 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 4 |
|   proxy server IPs held for review | 1 |
| Live checks performed this run | 1,795 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 219 |
| cdn | dead | 3 |
| cdn | game | 29 |
| cdn | loader | 39 |
| cdn | proxy | 5 |
| host | alive | 611 |
| host | dead | 407 |
| host | game | 479 |
| host | proxy | 2 |
| url | alive | 1 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 22,852 |
| `domains-priority.txt` entries | 22,852 |
| `urls.txt` entries | 10,787 |
| `proxyips.txt` entries (proxy server IPs) | 45 |
| CDN owners blocked at owner level | 81 |
| CDN repos blocked at repo level | 30 |
| npm packages blocked | 44 |
| Game engines blocked at owner level (learned + seeded) | 29 |
| CDN mirror hosts covered | 25 |
| Waiting for a human decision (`review/held.txt`) | 9 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 2,031 |
| cdn | dismissed | 64 |
| cdn | pending | 198 |
| cdn | rejected | 2,663 |
| host | confirmed | 3,493 |
| host | dismissed | 126 |
| host | new | 9,174 |
| host | pending | 3,510 |
| host | rejected | 9,045 |
| url | confirmed | 102 |
| url | pending | 17 |
| url | rejected | 66 |

## Lists

| List | Entries |
|---|---:|
| cascas2-classroom | 54 |
| cascas2-lite | 44 |
| cascas2-mega | 141 |
| game-proxy-gist | 393 |
| josuha-games | 13,130 |
| nuneze54-games | 2,590 |
