# Latest collector run

Run: 2026-12-18 05:12 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,352 |
| GitHub repository searches | 33 |
| GitHub repositories examined | 2,053 |
| README files scanned for links | 62 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,819 |
| YouTube searches (video descriptions and comments) | 26 |
|   extra result pages fetched for full queries | 1 |
|   channels followed | 57 |
|   channel upload lists checked | 57 |
|   new videos found through followed channels | 5 |
|   videos examined | 36 |
|   videos relevant (bypass wording in title/description) | 27 |
|   videos re-read for links added after upload | 19 |
|   videos removed since they were first read | 0 |
|   links harvested | 54 |
|     from titles and descriptions | 50 |
|     from comments only | 4 |
|     added after the first read | 30 |
|   videos with comments disabled or unavailable | 3 |
|   API quota units used, searches excluded (10,000/day) | 105 |
|   search calls so far today (100/day) | 52 |
|   searches left for a later run (daily search cap) | 0 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 10,378 |
|   name hits in the changes feed | 183 |
|   registry searches (seed words, learned words, maintainers) | 33 |
|   maintainer accounts expanded | 10 |
|   maintainer accounts skipped (company-sized, >100 packages) | 2 |
|   packages triaged (packument + file listing) | 56 |
|   rejected at triage: listed but no page-like file inside | 50 |
|   rejected at triage: pages only under test/example/docs | 1 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 3 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 2 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 37 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 16 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 0 |
| CDN owners expanded (repo listings) | 40 |
| CDN owner repositories listed | 808 |
| CDN entry files found in owner repos | 1,192 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 487 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 1 |
| Links examined by the filters | 47,269 |
|   dropped: allowlist | 7,103 |
|   dropped: known non-game service | 720 |
|   dropped: bare hosting-platform domain | 3 |
|   dropped: README link with no game/bypass hint | 11,745 |
|   dropped: CDN file that isn't a page (js/css/img) | 1 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 4 |
| urlscan.io searches (proxy framework files, page titles) | 5 |
|   urlscan.io results examined | 308 |
|   skipped as wildcard-DNS noise | 229 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 18 |
| Sites re-queued after a fingerprint upgrade | 0 |
| Links with a CDN path shape on unknown hosts | 0 |
| Unknown hosts tested for being a new CDN/mirror | 0 |
|   live checks on those hosts | 0 |
|   new CDNs/mirrors confirmed this run | 0 |
| Discovered sites held for review: top-ranked domain | 1 |
| Discovered sites held for review: established site, only a sub-page is a game | 0 |
| Discovered sites held for review: possible domain shadowing | 0 |
| Stalled bypass-list sites blocked as clones of known bypass pages | 5 |
| Stalled bypass-list sites blocked for impersonating a known service | 0 |
| Stalled bypass-list sites held for review (second signal) | 2 |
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
|   left out as ordinary game sites (FortiGate Games category) | 3 |
| Hostnames resolved for proxy-server detection | 12 |
|   servers excluded as shared hosting | 29 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 3 |
|   proxy server IPs held for review | 1 |
| Live checks performed this run | 1,508 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 3 |
| cdn | dead | 1 |
| cdn | game | 1 |
| cdn | loader | 3 |
| host | alive | 973 |
| host | dead | 499 |
| host | game | 13 |
| host | proxy | 5 |
| url | alive | 6 |
| url | dead | 4 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 8,327 |
| `domains-priority.txt` entries | 8,327 |
| `urls.txt` entries | 12,350 |
| `proxyips.txt` entries (proxy server IPs) | 53 |
| CDN owners blocked at owner level | 89 |
| CDN repos blocked at repo level | 29 |
| npm packages blocked | 46 |
| Game engines blocked at owner level (learned + seeded) | 29 |
| CDN mirror hosts covered | 27 |
| Waiting for a human decision (`review/held.txt`) | 17 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 2,231 |
| cdn | dismissed | 65 |
| cdn | pending | 114 |
| cdn | rejected | 2,890 |
| host | confirmed | 6,389 |
| host | dismissed | 140 |
| host | pending | 949 |
| host | rejected | 18,551 |
| url | confirmed | 105 |
| url | dismissed | 1 |
| url | pending | 10 |
| url | rejected | 83 |

## Lists

| List | Entries |
|---|---:|
| cascas2-classroom | 54 |
| cascas2-lite | 44 |
| cascas2-mega | 141 |
| game-proxy-gist | 393 |
| josuha-games | 13,130 |
| nuneze54-games | 2,590 |
