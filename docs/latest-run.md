# Latest collector run

Run: 2026-12-21 05:12 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,352 |
| GitHub repository searches | 34 |
| GitHub repositories examined | 2,073 |
| README files scanned for links | 72 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,856 |
| YouTube searches (video descriptions and comments) | 25 |
|   extra result pages fetched for full queries | 0 |
|   channels followed | 81 |
|   channel upload lists checked | 81 |
|   new videos found through followed channels | 4 |
|   videos examined | 23 |
|   videos relevant (bypass wording in title/description) | 21 |
|   videos re-read for links added after upload | 150 |
|   videos removed since they were first read | 0 |
|   links harvested | 104 |
|     from titles and descriptions | 104 |
|     from comments only | 0 |
|     added after the first read | 93 |
|   videos with comments disabled or unavailable | 14 |
|   API quota units used, searches excluded (10,000/day) | 250 |
|   search calls so far today (100/day) | 50 |
|   searches left for a later run (daily search cap) | 0 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 11,730 |
|   name hits in the changes feed | 150 |
|   registry searches (seed words, learned words, maintainers) | 46 |
|   maintainer accounts expanded | 14 |
|   maintainer accounts skipped (company-sized, >100 packages) | 11 |
|   packages triaged (packument + file listing) | 50 |
|   rejected at triage: listed but no page-like file inside | 41 |
|   rejected at triage: pages only under test/example/docs | 0 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 4 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 5 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 38 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 16 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 0 |
| CDN owners expanded (repo listings) | 40 |
| CDN owner repositories listed | 1,052 |
| CDN entry files found in owner repos | 983 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 388 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 2 |
| Links examined by the filters | 49,384 |
|   dropped: allowlist | 8,468 |
|   dropped: known non-game service | 1,177 |
|   dropped: bare hosting-platform domain | 3 |
|   dropped: README link with no game/bypass hint | 10,512 |
|   dropped: CDN file that isn't a page (js/css/img) | 2 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 5 |
| urlscan.io searches (proxy framework files, page titles) | 5 |
|   urlscan.io results examined | 263 |
|   skipped as wildcard-DNS noise | 199 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 3 |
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
| Hostnames resolved for proxy-server detection | 7 |
|   servers excluded as shared hosting | 28 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 6 |
|   proxy server IPs held for review | 1 |
| Live checks performed this run | 47 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 24 |
| cdn | game | 1 |
| cdn | loader | 1 |
| host | alive | 10 |
| host | dead | 3 |
| host | game | 4 |
| host | proxy | 2 |
| url | alive | 1 |
| url | dead | 1 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 8,601 |
| `domains-priority.txt` entries | 8,601 |
| `urls.txt` entries | 12,616 |
| `proxyips.txt` entries (proxy server IPs) | 56 |
| CDN owners blocked at owner level | 92 |
| CDN repos blocked at repo level | 29 |
| npm packages blocked | 47 |
| Game engines blocked at owner level (learned + seeded) | 29 |
| CDN mirror hosts covered | 27 |
| Waiting for a human decision (`review/held.txt`) | 28 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 2,253 |
| cdn | dismissed | 70 |
| cdn | pending | 38 |
| cdn | rejected | 3,031 |
| host | confirmed | 6,618 |
| host | dismissed | 156 |
| host | pending | 184 |
| host | rejected | 19,732 |
| url | confirmed | 109 |
| url | dismissed | 1 |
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
