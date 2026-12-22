# Latest collector run

Run: 2026-12-22 05:09 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,352 |
| GitHub repository searches | 34 |
| GitHub repositories examined | 2,082 |
| README files scanned for links | 50 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,855 |
| YouTube searches (video descriptions and comments) | 25 |
|   extra result pages fetched for full queries | 0 |
|   channels followed | 88 |
|   channel upload lists checked | 88 |
|   new videos found through followed channels | 0 |
|   videos examined | 10 |
|   videos relevant (bypass wording in title/description) | 10 |
|   videos re-read for links added after upload | 0 |
|   videos removed since they were first read | 0 |
|   links harvested | 2 |
|     from titles and descriptions | 2 |
|     from comments only | 0 |
|     added after the first read | 0 |
|   videos with comments disabled or unavailable | 1 |
|   API quota units used, searches excluded (10,000/day) | 99 |
|   search calls so far today (100/day) | 50 |
|   searches left for a later run (daily search cap) | 0 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 11,668 |
|   name hits in the changes feed | 139 |
|   registry searches (seed words, learned words, maintainers) | 34 |
|   maintainer accounts expanded | 10 |
|   maintainer accounts skipped (company-sized, >100 packages) | 3 |
|   packages triaged (packument + file listing) | 15 |
|   rejected at triage: listed but no page-like file inside | 13 |
|   rejected at triage: pages only under test/example/docs | 0 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 1 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 0 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 38 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 16 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 0 |
| CDN owners expanded (repo listings) | 40 |
| CDN owner repositories listed | 942 |
| CDN entry files found in owner repos | 1,144 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 400 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 2 |
| Links examined by the filters | 38,125 |
|   dropped: allowlist | 4,407 |
|   dropped: known non-game service | 1,590 |
|   dropped: bare hosting-platform domain | 2 |
|   dropped: README link with no game/bypass hint | 4,203 |
|   dropped: CDN file that isn't a page (js/css/img) | 1 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 3 |
| urlscan.io searches (proxy framework files, page titles) | 0 |
|   urlscan.io results examined | 0 |
|   skipped as wildcard-DNS noise | 0 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 2 |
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
|   servers excluded as shared hosting | 27 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 5 |
|   proxy server IPs held for review | 1 |
| Live checks performed this run | 47 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 31 |
| cdn | game | 4 |
| cdn | loader | 8 |
| cdn | proxy | 2 |
| host | alive | 1 |
| host | game | 1 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 8,683 |
| `domains-priority.txt` entries | 8,683 |
| `urls.txt` entries | 13,029 |
| `proxyips.txt` entries (proxy server IPs) | 57 |
| CDN owners blocked at owner level | 95 |
| CDN repos blocked at repo level | 29 |
| npm packages blocked | 47 |
| Game engines blocked at owner level (learned + seeded) | 29 |
| CDN mirror hosts covered | 28 |
| Waiting for a human decision (`review/held.txt`) | 37 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 2,288 |
| cdn | dismissed | 70 |
| cdn | pending | 74 |
| cdn | rejected | 3,044 |
| host | confirmed | 6,668 |
| host | dismissed | 175 |
| host | pending | 144 |
| host | rejected | 19,895 |
| url | confirmed | 107 |
| url | dismissed | 3 |
| url | pending | 2 |
| url | rejected | 100 |

## Lists

| List | Entries |
|---|---:|
| cascas2-classroom | 54 |
| cascas2-lite | 44 |
| cascas2-mega | 141 |
| game-proxy-gist | 393 |
| josuha-games | 13,130 |
| nuneze54-games | 2,590 |
