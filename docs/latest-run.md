# Latest collector run

Run: 2026-12-19 17:02 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,352 |
| GitHub repository searches | 34 |
| GitHub repositories examined | 2,061 |
| README files scanned for links | 45 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,843 |
| YouTube searches (video descriptions and comments) | 26 |
|   extra result pages fetched for full queries | 1 |
|   channels followed | 75 |
|   channel upload lists checked | 75 |
|   new videos found through followed channels | 0 |
|   videos examined | 23 |
|   videos relevant (bypass wording in title/description) | 23 |
|   videos re-read for links added after upload | 0 |
|   videos removed since they were first read | 0 |
|   links harvested | 37 |
|     from titles and descriptions | 37 |
|     from comments only | 0 |
|     added after the first read | 0 |
|   videos with comments disabled or unavailable | 0 |
|   API quota units used, searches excluded (10,000/day) | 99 |
|   search calls so far today (100/day) | 26 |
|   searches left for a later run (daily search cap) | 0 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 10,174 |
|   name hits in the changes feed | 137 |
|   registry searches (seed words, learned words, maintainers) | 21 |
|   maintainer accounts expanded | 0 |
|   maintainer accounts skipped (company-sized, >100 packages) | 0 |
|   packages triaged (packument + file listing) | 25 |
|   rejected at triage: listed but no page-like file inside | 19 |
|   rejected at triage: pages only under test/example/docs | 0 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 3 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 3 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 37 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 16 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 0 |
| CDN owners expanded (repo listings) | 4 |
| CDN owner repositories listed | 0 |
| CDN entry files found in owner repos | 0 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 488 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 1 |
| Links examined by the filters | 28,558 |
|   dropped: allowlist | 2,215 |
|   dropped: known non-game service | 93 |
|   dropped: bare hosting-platform domain | 2 |
|   dropped: README link with no game/bypass hint | 2,089 |
|   dropped: CDN file that isn't a page (js/css/img) | 2 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 4 |
| urlscan.io searches (proxy framework files, page titles) | 0 |
|   urlscan.io results examined | 0 |
|   skipped as wildcard-DNS noise | 0 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 0 |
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
| List domains checked in DNS for dead-domain maintenance | 2 |
|   no answer / inconclusive (re-checked later) | 2 |
|   answered 'does not exist' (NXDOMAIN) | 0 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 1 |
|   failing, not yet dropped (need 3 checks over 14 days) | 0 |
|   came back to life and returned to the feed | 0 |
| Held sites re-checked because the allowlist no longer covers them | 0 |
| Eval-first list sites not yet checked (backlog) | 0 |
| Eval-first list sites confirmed as bypass-corridor sites | 0 |
|   live sites that name themselves bypass sites (no page markers) | 0 |
|   left out as ordinary game sites (FortiGate Games category) | 0 |
| Hostnames resolved for proxy-server detection | 1 |
|   servers excluded as shared hosting | 36 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 3 |
|   proxy server IPs held for review | 1 |
| Live checks performed this run | 10 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 3 |
| cdn | loader | 1 |
| host | alive | 3 |
| host | dead | 1 |
| host | game | 1 |
| url | alive | 1 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 8,487 |
| `domains-priority.txt` entries | 8,487 |
| `urls.txt` entries | 12,745 |
| `proxyips.txt` entries (proxy server IPs) | 56 |
| CDN owners blocked at owner level | 89 |
| CDN repos blocked at repo level | 30 |
| npm packages blocked | 47 |
| Game engines blocked at owner level (learned + seeded) | 29 |
| CDN mirror hosts covered | 27 |
| Waiting for a human decision (`review/held.txt`) | 14 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 2,229 |
| cdn | dismissed | 70 |
| cdn | pending | 62 |
| cdn | rejected | 2,956 |
| host | confirmed | 6,516 |
| host | dismissed | 156 |
| host | pending | 270 |
| host | rejected | 19,457 |
| url | confirmed | 109 |
| url | dismissed | 1 |
| url | pending | 9 |
| url | rejected | 91 |

## Lists

| List | Entries |
|---|---:|
| cascas2-classroom | 54 |
| cascas2-lite | 44 |
| cascas2-mega | 141 |
| game-proxy-gist | 393 |
| josuha-games | 13,130 |
| nuneze54-games | 2,590 |
