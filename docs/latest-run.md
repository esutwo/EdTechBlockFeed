# Latest collector run

Run: 2026-12-18 01:08 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 6 |
| List entries parsed and normalized | 16,352 |
| GitHub repository searches | 33 |
| GitHub repositories examined | 2,050 |
| README files scanned for links | 56 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,819 |
| YouTube searches (video descriptions and comments) | 0 |
|   extra result pages fetched for full queries | 0 |
|   channels followed | 57 |
|   channel upload lists checked | 57 |
|   new videos found through followed channels | 6 |
|   videos examined | 6 |
|   videos relevant (bypass wording in title/description) | 3 |
|   videos re-read for links added after upload | 5 |
|   videos removed since they were first read | 0 |
|   links harvested | 3 |
|     from titles and descriptions | 3 |
|     from comments only | 0 |
|     added after the first read | 0 |
|   videos with comments disabled or unavailable | 2 |
|   API quota units used, searches excluded (10,000/day) | 66 |
|   search calls so far today (100/day) | 26 |
|   searches left for a later run (daily search cap) | 0 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| npm registry: publishes scanned from the changes feed | 11,933 |
|   name hits in the changes feed | 192 |
|   registry searches (seed words, learned words, maintainers) | 46 |
|   maintainer accounts expanded | 13 |
|   maintainer accounts skipped (company-sized, >100 packages) | 12 |
|   packages triaged (packument + file listing) | 66 |
|   rejected at triage: listed but no page-like file inside | 45 |
|   rejected at triage: pages only under test/example/docs | 0 |
|   rejected at triage: generic word (game, math...) without a static-site shape | 20 |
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
| CDN owner repositories listed | 1,323 |
| CDN entry files found in owner repos | 1,548 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 387 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 2 |
| Links examined by the filters | 42,194 |
|   dropped: allowlist | 6,206 |
|   dropped: known non-game service | 187 |
|   dropped: bare hosting-platform domain | 3 |
|   dropped: README link with no game/bypass hint | 8,354 |
|   dropped: CDN file that isn't a page (js/css/img) | 1 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 5 |
| urlscan.io searches (proxy framework files, page titles) | 0 |
|   urlscan.io results examined | 0 |
|   skipped as wildcard-DNS noise | 0 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 41 |
| Sites re-queued after a fingerprint upgrade | 0 |
| Links with a CDN path shape on unknown hosts | 0 |
| Unknown hosts tested for being a new CDN/mirror | 0 |
|   live checks on those hosts | 0 |
|   new CDNs/mirrors confirmed this run | 0 |
| Discovered sites held for review: top-ranked domain | 2 |
| Discovered sites held for review: established site, only a sub-page is a game | 0 |
| Discovered sites held for review: possible domain shadowing | 0 |
| Stalled bypass-list sites blocked as clones of known bypass pages | 0 |
| Stalled bypass-list sites blocked for impersonating a known service | 0 |
| Stalled bypass-list sites held for review (second signal) | 0 |
| List domains checked in DNS for dead-domain maintenance | 3 |
|   no answer / inconclusive (re-checked later) | 2 |
|   answered 'does not exist' (NXDOMAIN) | 1 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 1 |
|   failing, not yet dropped (need 3 checks over 14 days) | 0 |
|   came back to life and returned to the feed | 0 |
| Held sites re-checked because the allowlist no longer covers them | 0 |
| Eval-first list sites not yet checked (backlog) | 0 |
| Eval-first list sites confirmed as bypass-corridor sites | 3 |
|   live sites that name themselves bypass sites (no page markers) | 0 |
|   left out as ordinary game sites (FortiGate Games category) | 3 |
| Hostnames resolved for proxy-server detection | 2,644 |
|   servers excluded as shared hosting | 29 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 5 |
|   proxy server IPs held for review | 1 |
| Live checks performed this run | 2,537 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 113 |
| cdn | dead | 20 |
| cdn | game | 283 |
| cdn | loader | 463 |
| cdn | proxy | 158 |
| host | alive | 933 |
| host | dead | 557 |
| host | game | 9 |
| url | alive | 1 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 8,306 |
| `domains-priority.txt` entries | 8,306 |
| `urls.txt` entries | 12,304 |
| `proxyips.txt` entries (proxy server IPs) | 53 |
| CDN owners blocked at owner level | 88 |
| CDN repos blocked at repo level | 29 |
| npm packages blocked | 45 |
| Game engines blocked at owner level (learned + seeded) | 29 |
| CDN mirror hosts covered | 27 |
| Waiting for a human decision (`review/held.txt`) | 15 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 2,199 |
| cdn | dismissed | 65 |
| cdn | pending | 77 |
| cdn | rejected | 2,890 |
| host | confirmed | 6,369 |
| host | dismissed | 140 |
| host | pending | 3,841 |
| host | rejected | 15,642 |
| url | confirmed | 105 |
| url | dismissed | 1 |
| url | pending | 8 |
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
