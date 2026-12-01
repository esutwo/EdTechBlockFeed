# Latest collector run

Run: 2026-12-01 00:59 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 14 |
| List entries parsed and normalized | 87,306 |
| GitHub repository searches | 31 |
| GitHub repositories examined | 1,822 |
| README files scanned for links | 60 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,683 |
| Certificate Transparency queries | 0 |
| Certificates examined | 0 |
|   certificate-log source unreachable this run (skipped) | 1 |
| CDN owners expanded (repo listings) | 40 |
| CDN owner repositories listed | 1,249 |
| CDN entry files found in owner repos | 1,347 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 570 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 0 |
| Links examined by the filters | 34,072 |
|   dropped: allowlist | 14,924 |
|   dropped: known non-game service | 212 |
|   dropped: bare hosting-platform domain | 1 |
|   dropped: README link with no game/bypass hint | 8,038 |
|   dropped: CDN file that isn't a page (js/css/img) | 1 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 11 |
| urlscan.io searches (proxy framework files, page titles) | 0 |
|   urlscan.io results examined | 0 |
|   skipped as wildcard-DNS noise | 0 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 36 |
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
| List domains checked in DNS for dead-domain maintenance | 1,270 |
|   no answer / inconclusive (re-checked later) | 754 |
|   answered 'does not exist' (NXDOMAIN) | 514 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 0 |
|   failing, not yet dropped (need 3 checks over 14 days) | 4,710 |
|   came back to life and returned to the feed | 0 |
| Hostnames resolved for proxy-server detection | 808 |
|   servers excluded as shared hosting | 5 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 0 |
|   proxy server IPs held for review | 0 |
| Live checks performed this run | 228 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 32 |
| cdn | dead | 2 |
| cdn | game | 1 |
| cdn | loader | 5 |
| host | alive | 122 |
| host | dead | 30 |
| host | game | 18 |
| host | proxy | 17 |
| url | game | 1 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 85,665 |
| `domains-priority.txt` entries | 25,614 |
| `urls.txt` entries | 6,300 |
| `proxyips.txt` entries (proxy server IPs) | 24 |
| CDN owners blocked at owner level | 69 |
| CDN repos blocked at repo level | 26 |
| npm packages blocked | 6 |
| Game engines blocked at owner level (learned + seeded) | 21 |
| CDN mirror hosts covered | 21 |
| Waiting for a human decision (`review/held.txt`) | 11 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 1,641 |
| cdn | dismissed | 19 |
| cdn | pending | 25 |
| cdn | rejected | 1,987 |
| host | confirmed | 1,383 |
| host | dismissed | 66 |
| host | pending | 35 |
| host | rejected | 6,860 |
| url | confirmed | 60 |
| url | rejected | 9 |

## Lists

| List | Entries |
|---|---:|
| adguard-services-gaming | 231 |
| bridgerhung-games | 150 |
| cascas2-classroom | 54 |
| cascas2-lite | 44 |
| cascas2-mega | 141 |
| dkorunic-browser-games | 1,000 |
| game-proxy-gist | 393 |
| gjohnpaull-games | 35,636 |
| josuha-games | 13,098 |
| marcuccione-browser-games | 91 |
| mmcohen-online-games | 65 |
| nuneze54-games | 2,587 |
| panamastem-minigames | 164 |
| ut1-games | 33,652 |
