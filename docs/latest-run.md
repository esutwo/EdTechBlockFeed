# Latest collector run

Run: 2026-12-23 01:04 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,352 |
| GitHub repository searches | 34 |
| GitHub repositories examined | 2,085 |
| README files scanned for links | 76 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,855 |
| YouTube searches (video descriptions and comments) | 0 |
|   extra result pages fetched for full queries | 0 |
|   channels followed | 93 |
|   channel upload lists checked | 93 |
|   new videos found through followed channels | 10 |
|   videos examined | 10 |
|   videos relevant (bypass wording in title/description) | 7 |
|   videos re-read for links added after upload | 72 |
|   videos removed since they were first read | 0 |
|   links harvested | 21 |
|     from titles and descriptions | 21 |
|     from comments only | 0 |
|     added after the first read | 15 |
|   videos with comments disabled or unavailable | 4 |
|   API quota units used, searches excluded (10,000/day) | 168 |
|   search calls so far today (100/day) | 25 |
|   searches left for a later run (daily search cap) | 0 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 15,193 |
|   name hits in the changes feed | 152 |
|   registry searches (seed words, learned words, maintainers) | 46 |
|   maintainer accounts expanded | 14 |
|   maintainer accounts skipped (company-sized, >100 packages) | 11 |
|   packages triaged (packument + file listing) | 23 |
|   rejected at triage: listed but no page-like file inside | 19 |
|   rejected at triage: pages only under test/example/docs | 0 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 3 |
|   rejected at triage: no file listing and not static-shaped | 0 |
|   candidates handed to the fingerprint | 1 |
|   already removed by npm (security holding package) | 0 |
|   decoy words learned from confirmed names | 38 |
|   changes feed unavailable | 0 |
| Certificate Transparency queries | 16 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 0 |
| CDN owners expanded (repo listings) | 40 |
| CDN owner repositories listed | 1,222 |
| CDN entry files found in owner repos | 1,427 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 388 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 2 |
| Links examined by the filters | 41,232 |
|   dropped: allowlist | 2,704 |
|   dropped: known non-game service | 263 |
|   dropped: bare hosting-platform domain | 2 |
|   dropped: README link with no game/bypass hint | 9,394 |
|   dropped: CDN file that isn't a page (js/css/img) | 2 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 4 |
| urlscan.io searches (proxy framework files, page titles) | 5 |
|   urlscan.io results examined | 243 |
|   skipped as wildcard-DNS noise | 153 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 49 |
| Sites re-queued after a fingerprint upgrade | 0 |
| Links with a CDN path shape on unknown hosts | 0 |
| Unknown hosts tested for being a new CDN/mirror | 0 |
|   live checks on those hosts | 0 |
|   new CDNs/mirrors confirmed this run | 0 |
| Discovered sites held for review: top-ranked domain | 6 |
| Discovered sites held for review: established site, only a sub-page is a game | 0 |
| Discovered sites held for review: possible domain shadowing | 0 |
| Stalled bypass-list sites blocked as clones of known bypass pages | 10 |
| Stalled bypass-list sites blocked for impersonating a known service | 0 |
| Stalled bypass-list sites held for review (second signal) | 0 |
| List domains checked in DNS for dead-domain maintenance | 9 |
|   no answer / inconclusive (re-checked later) | 2 |
|   answered 'does not exist' (NXDOMAIN) | 0 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 1 |
|   failing, not yet dropped (need 3 checks over 14 days) | 0 |
|   came back to life and returned to the feed | 0 |
| Held sites re-checked because the allowlist no longer covers them | 0 |
| Eval-first list sites not yet checked (backlog) | 0 |
| Eval-first list sites confirmed as bypass-corridor sites | 961 |
|   live sites that name themselves bypass sites (no page markers) | 32 |
|   left out as ordinary game sites (FortiGate Games category) | 1 |
| Hostnames resolved for proxy-server detection | 2,835 |
|   servers excluded as shared hosting | 33 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 3 |
|   proxy server IPs held for review | 1 |
| Live checks performed this run | 2,521 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 905 |
| cdn | dead | 11 |
| cdn | game | 40 |
| cdn | loader | 58 |
| cdn | proxy | 7 |
| host | alive | 364 |
| host | dead | 76 |
| host | game | 1,021 |
| host | loader | 6 |
| host | proxy | 31 |
| url | alive | 1 |
| url | dead | 1 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 8,752 |
| `domains-priority.txt` entries | 8,752 |
| `urls.txt` entries | 13,029 |
| `proxyips.txt` entries (proxy server IPs) | 58 |
| CDN owners blocked at owner level | 95 |
| CDN repos blocked at repo level | 29 |
| npm packages blocked | 47 |
| Game engines blocked at owner level (learned + seeded) | 29 |
| CDN mirror hosts covered | 28 |
| Waiting for a human decision (`review/held.txt`) | 47 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 2,298 |
| cdn | dismissed | 70 |
| cdn | pending | 46 |
| cdn | rejected | 3,077 |
| host | confirmed | 6,733 |
| host | dismissed | 175 |
| host | pending | 187 |
| host | rejected | 20,017 |
| url | confirmed | 107 |
| url | dismissed | 3 |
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
