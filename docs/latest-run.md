# Latest collector run

Run: 2026-12-02 23:09 UTC  
Generated automatically by `collector/collect.py`. See [how-it-works.md](how-it-works.md) for what each check does.

## Checks performed

| Check | Count |
|---|---:|
| Curated lists downloaded | 14 |
| List entries parsed and normalized | 87,339 |
| GitHub repository searches | 31 |
| GitHub repositories examined | 1,848 |
| README files scanned for links | 11 |
| Student link-list pages scanned | 8 |
| Links harvested from link lists | 6,698 |
| YouTube searches (video descriptions and comments) | 29 |
|   videos examined | 160 |
|   videos relevant (bypass wording in title/description) | 152 |
|   links harvested | 592 |
|   videos with comments disabled or unavailable | 11 |
|   API quota units used (free tier: 10,000/day) | 3,056 |
|   skipped: YOUTUBE_API_KEY not set | 0 |
|   daily quota exhausted | 0 |
| Certificate Transparency queries | 0 |
| Certificate names examined (last few days only) | 0 |
|   names matching a keyword or look-alike term | 0 |
|   certificate-log source unreachable this run (skipped) | 0 |
| CDN owners expanded (repo listings) | 3 |
| CDN owner repositories listed | 0 |
| CDN entry files found in owner repos | 0 |
| GitHub code searches for loader files | 6 |
| Loader-candidate files from code search | 570 |
|   code searches that failed (check CODE_SEARCH_TOKEN) | 0 |
| Links examined by the filters | 19,053 |
|   dropped: allowlist | 4,434 |
|   dropped: known non-game service | 63 |
|   dropped: bare hosting-platform domain | 1 |
|   dropped: README link with no game/bypass hint | 5,546 |
|   dropped: CDN file that isn't a page (js/css/img) | 1 |
|   dropped: CDN owner on allowlist | 0 |
|   dropped: CDN file in a test/fixture folder | 10 |
| urlscan.io searches (proxy framework files, page titles) | 0 |
|   urlscan.io results examined | 0 |
|   skipped as wildcard-DNS noise | 0 |
| Repositories listed from watched GitHub orgs | 135 |
| Script URLs from confirmed pages re-queued for mirror detection | 0 |
| Game engines (GitHub owners) newly confirmed from page scripts | 0 |
| Sites with domain-shadowing DNS signals | 76 |
| Sites re-queued after a fingerprint upgrade | 0 |
| Links with a CDN path shape on unknown hosts | 0 |
| Unknown hosts tested for being a new CDN/mirror | 0 |
|   live checks on those hosts | 0 |
|   new CDNs/mirrors confirmed this run | 0 |
| Discovered sites held for review: top-ranked domain | 2 |
| Discovered sites held for review: established site, only a sub-page is a game | 0 |
| Discovered sites held for review: possible domain shadowing | 0 |
| Stalled bypass-list sites blocked as clones of known bypass pages | 83 |
| Stalled bypass-list sites blocked for impersonating a known service | 4 |
| Stalled bypass-list sites held for review (second signal) | 4 |
| List domains checked in DNS for dead-domain maintenance | 749 |
|   no answer / inconclusive (re-checked later) | 749 |
|   answered 'does not exist' (NXDOMAIN) | 0 |
|   DNS check skipped (resolvers unreachable) | 0 |
| Dead list domains kept out of the feed | 0 |
|   failing, not yet dropped (need 3 checks over 14 days) | 4,710 |
|   came back to life and returned to the feed | 0 |
| Hostnames resolved for proxy-server detection | 104 |
|   servers excluded as shared hosting | 22 |
|   servers excluded by network owner (cloud, CDN, parking, shared) | 1 |
|   proxy server IPs held for review | 1 |
| Live checks performed this run | 330 |

## Live check results

| Entry type | Result | Count |
|---|---|---:|
| cdn | alive | 2 |
| cdn | loader | 7 |
| host | alive | 186 |
| host | dead | 45 |
| host | game | 17 |
| host | loader | 10 |
| host | proxy | 18 |
| url | alive | 34 |
| url | dead | 2 |
| url | game | 1 |
| url | loader | 6 |
| url | proxy | 2 |

## Feed output

| Item | Count |
|---|---:|
| `domains.txt` entries | 85,901 |
| `domains-priority.txt` entries | 25,850 |
| `urls.txt` entries | 6,450 |
| `proxyips.txt` entries (proxy server IPs) | 33 |
| CDN owners blocked at owner level | 69 |
| CDN repos blocked at repo level | 27 |
| npm packages blocked | 6 |
| Game engines blocked at owner level (learned + seeded) | 21 |
| CDN mirror hosts covered | 21 |
| Waiting for a human decision (`review/held.txt`) | 8 |

## Tracked discoveries

| Entry type | Status | Count |
|---|---|---:|
| cdn | confirmed | 1,648 |
| cdn | dismissed | 20 |
| cdn | pending | 27 |
| cdn | rejected | 2,012 |
| host | confirmed | 1,550 |
| host | dismissed | 78 |
| host | pending | 242 |
| host | rejected | 6,893 |
| url | confirmed | 87 |
| url | pending | 18 |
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
| josuha-games | 13,130 |
| marcuccione-browser-games | 91 |
| mmcohen-online-games | 65 |
| nuneze54-games | 2,588 |
| panamastem-minigames | 164 |
| ut1-games | 33,652 |
