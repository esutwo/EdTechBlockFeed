# Latest collector run

Run: 2026-12-18 07:24 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,352 |
| GitHub repository searches | 33 |
| GitHub repositories examined | 2,054 |
| README files scanned for links | 46 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,819 |
| YouTube searches (video descriptions and comments) | 0 |
|   extra result pages fetched for full queries | 0 |
|   channels followed | 0 |
|   channel upload lists checked | 0 |
|   new videos found through followed channels | 0 |
|   videos examined | 0 |
|   videos relevant (bypass wording in title/description) | 0 |
|   videos re-read for links added after upload | 0 |
|   videos removed since they were first read | 0 |
|   links harvested | 0 |
|     from titles and descriptions | 0 |
|     from comments only | 0 |
|     added after the first read | 0 |
|   videos with comments disabled or unavailable | 0 |
|   API quota units used, searches excluded (10,000/day) | 0 |
|   search calls so far today (100/day) | 0 |
|   searches left for a later run (daily search cap) | 0 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 6,672 |
|   name hits in the changes feed | 114 |
|   registry searches (seed words, learned words, maintainers) | 22 |
|   maintainer accounts expanded | 1 |
|   maintainer accounts skipped (company-sized, >100 packages) | 0 |
|   packages triaged (packument + file listing) | 24 |
|   rejected at triage: listed but no page-like file inside | 19 |
|   rejected at triage: pages only under test/example/docs | 0 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 1 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 3 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 37 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 0 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 1 |
| CDN owners expanded (repo listings) | 7 |
| CDN owner repositories listed | 133 |
| CDN entry files found in owner repos | 150 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 387 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 2 |
| Links examined by the filters | 40,954 |
|   dropped: allowlist | 15,227 |
|   dropped: known non-game service | 234 |
|   dropped: bare hosting-platform domain | 2 |
|   dropped: README link with no game/bypass hint | 1,174 |
|   dropped: CDN file that isn't a page (js/css/img) | 1 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 4 |
| urlscan.io searches (proxy framework files, page titles) | 0 |
|   urlscan.io results examined | 0 |
|   skipped as wildcard-DNS noise | 0 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 126 |
| Sites re-queued after a fingerprint upgrade | 0 |
| Links with a CDN path shape on unknown hosts | 0 |
| Unknown hosts tested for being a new CDN/mirror | 0 |
|   live checks on those hosts | 0 |
|   new CDNs/mirrors confirmed this run | 0 |
| Discovered sites held for review: top-ranked domain | 1 |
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
| Eval-first list sites confirmed as bypass-corridor sites | 1 |
|   live sites that name themselves bypass sites (no page markers) | 0 |
|   left out as ordinary game sites (FortiGate Games category) | 4 |
| Hostnames resolved for proxy-server detection | 5 |
|   servers excluded as shared hosting | 29 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 3 |
|   proxy server IPs held for review | 1 |
| Live checks performed this run | 1,183 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 7 |
| cdn | game | 1 |
| host | alive | 638 |
| host | dead | 351 |
| host | game | 130 |
| host | loader | 10 |
| host | proxy | 36 |
| url | alive | 4 |
| url | game | 2 |
| url | loader | 4 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 8,335 |
| `domains-priority.txt` entries | 8,335 |
| `urls.txt` entries | 12,396 |
| `proxyips.txt` entries (proxy server IPs) | 53 |
| CDN owners blocked at owner level | 89 |
| CDN repos blocked at repo level | 29 |
| npm packages blocked | 47 |
| Game engines blocked at owner level (learned + seeded) | 29 |
| CDN mirror hosts covered | 27 |
| Waiting for a human decision (`review/held.txt`) | 25 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 2,232 |
| cdn | dismissed | 65 |
| cdn | pending | 121 |
| cdn | rejected | 2,890 |
| host | confirmed | 6,395 |
| host | dismissed | 140 |
| host | pending | 687 |
| host | rejected | 18,824 |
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
