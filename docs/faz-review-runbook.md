# FortiAnalyzer review: runbook

Adds the district's own traffic to the daily review, so the feeds are measured
by what students actually hit and what is blocked by mistake, not only by what
the collector finds.

```
06:00  Local extraction (no AI)    FortiAnalyzer → counts only → private telemetry repo
07:13  Daily review (Claude agent) reads the counts + review/held.txt → one PR to approve
```

There is no orchestrator: the script runs first, the agent reads its output an
hour later. Status: **part A in burn-in** (set up and validated on a district
workstation on 2026-12-15; see A8); part B is written but not yet applied.

Nothing in this document is secret. The FortiAnalyzer address, ADOM, API key
and policy names live only in local files on the extraction machine (A3, A4).

---

## A. Local runtime (on a machine inside the network)

### A1. Requirements

| Need | Why |
|---|---|
| A machine that is on at 06:00 and can reach FortiAnalyzer over HTTPS | FortiAnalyzer refuses connections from cloud sessions (tested 2026-12-08) |
| Python 3.10+ (`py` launcher on Windows) | `tools/faz_extract.py` uses the standard library only |
| Git, and a clone of this repository | to run the script and get updates |
| A read-only FortiAnalyzer API user and key | the key already exists; its trusted-host list must include this machine |
| Logging: web filter, DNS filter and the proxy-IP deny policy logging to FortiAnalyzer | the counts come from those logs |

### A2. Private telemetry repository

Counts go to a **private** repository, never to this public one.

1. Create `esutwo/EdTechBlockFeed-telemetry` as a **private** repository, with a README only.
2. Give the extraction machine push access to that repository only: a fine-grained personal access token limited to it (Contents: read and write), or a deploy key with write access.
3. Store that credential on the machine only (for example Git Credential Manager). Never in a file in either repository.
4. Clone it next to this repository, for example `C:\ESU\EdTechBlockFeed-telemetry`.

Layout the agent expects:

```
counts/YYYY-MM-DD.json     one file per night (schema below)
README.md                  what this is; "counts only, no personal data"
```

### A3. API key file

Save the FortiAnalyzer API key in a file readable only by the account that runs the job:

- Windows: `C:\Users\<account>\.faz_key`, then remove inherited permissions so only that account can read it.
- Linux or macOS: `~/.faz_key` with `chmod 600`.

The script reads it from there and never prints it. Don't paste it into a chat or a repository.

### A4. Configuration file

`~/.config/esu-faz/config.json` (Windows: `C:\Users\<account>\.config\esu-faz\config.json`). Outside both repositories.

```json
{
  "faz_url": "https://<fortianalyzer-host>",
  "adom": "<adom name>",
  "key_file": "~/.faz_key",
  "verify_tls": true,
  "ca_file": "~/.config/esu-faz/faz-ca.pem",
  "site_label": "<district or ESU label>",
  "hours": 24,
  "page_size": 1000,
  "top_n": 500,
  "queries": [
    {"name": "games_url",  "logtype": "webfilter", "filter": "catdesc==\"ESU Threat Feed: Games URL\""},
    {"name": "games_cdns", "logtype": "webfilter", "filter": "catdesc==\"ESU Threat Feed: Games CDNs\"", "key": "url"},
    {"name": "games_dns",  "logtype": "dns",       "filter": "catdesc==\"ESU Threat Feed: Games DNS\""},
    {"name": "proxy_ips",  "logtype": "traffic",   "filter": "policyname==\"<proxy IP deny policy name>\" and action==deny"},
    {"name": "unrated",    "logtype": "webfilter", "filter": "catdesc==\"Unrated\" or catdesc==\"Newly Observed Domain\" or catdesc==\"Newly Registered Domain\""}
  ]
}
```

- The `catdesc` names must match the connector names on the FortiGates; check one log row in FortiAnalyzer.
- If filtering by name doesn't work on your FortiAnalyzer version, filter by category number instead (`cat==200`, and so on; numbers differ per site).
- `games_cdns` (the `urls.txt` list) can only match when the FortiGate sees the full URL, which for HTTPS needs deep inspection. With certificate inspection only, the firewall sees just the hostname, the path entries never match and this count stays at 0.
- `unrated` only returns rows if those categories are set to **Monitor** (or Block) in the student web filter profile. Allowed traffic in an Allow category isn't logged. It's optional: remove that entry to skip it.
- Set `verify_tls` to `false` only if FortiAnalyzer uses a self-signed certificate.
- `ca_file` is optional. Use it when Python reports `CERTIFICATE_VERIFY_FAILED ... unable to get local issuer certificate` although a browser trusts the site: FortiAnalyzer is then not sending its intermediate certificate. Save the issuing certificates (intermediate and root, PEM, public) in that file and leave `verify_tls` on. The file has to be refreshed if the certificate authority changes its intermediate; the lasting fix is to install the full chain on FortiAnalyzer.
- `stall_seconds` (default 600): a search that makes no progress for this long is recorded under `errors` instead of being counted short.
- Filtering by name with `==` works on FortiAnalyzer 7.4 (checked 2026-12-15).

### A5. First runs (by hand)

The script was validated against FortiAnalyzer 7.4 on 2026-12-15: for a fixed hour its counts matched FortiAnalyzer's own totals exactly. FortiAnalyzer scans lazily, so a page can come back short while the search is still running; the script waits for full pages and uses `total-count`. Repeat these steps on any other version.

1. `python tools/faz_extract.py --check`
   One hour, at most 200 rows per query. It prints only counts and errors.
2. Compare the counts with FortiAnalyzer's own log view for the same hour. For an exact comparison use a fixed window:
   `python tools/faz_extract.py --start "2026-12-15 08:00:00" --end "2026-12-15 08:59:59" --out C:\temp\faz-hour.json`
3. If a query fails, fix it in the config (filter syntax, ADOM name) or the script (API call shape). Check against the FortiAnalyzer JSON-RPC reference for your firmware.
4. Full run to a scratch file:
   `python tools/faz_extract.py --out C:\temp\faz-test.json`
5. Open the output and confirm it contains **no** usernames, device names, MAC addresses or source IPs. It should only hold hostnames or URL prefixes and numbers.

### A6. Output schema (`counts/YYYY-MM-DD.json`)

```json
{
  "schema": 1,
  "generated_at": "2026-12-16T12:00:05+00:00",
  "window": {"start": "...", "end": "...", "tz": "FortiAnalyzer local time"},
  "site": "<label>",
  "feeds": {
    "games_url":  {"blocks": 0, "devices": 0, "firewalls": 0, "hosts": 0, "by_hour": {},
                   "top": [{"host": "example.com", "blocks": 0, "devices": 0, "firewalls": 0}]},
    "games_cdns": {"...": "top[].host is host/path prefix, e.g. cdn.jsdelivr.net/gh/owner"},
    "games_dns":  {},
    "proxy_ips":  {"...": "top[].host is the server IP"}
  },
  "unrated": {"...": "same shape, or null"},
  "errors": []
}
```

Devices are counted with a salt that exists only for one run, so a count can't be traced to an address or joined across days.

### A7. Nightly job

A full run takes 35 to 40 minutes for a day of roughly 130,000 web blocks and 180,000 unrated hits (FortiAnalyzer returns about 15,000 rows a minute), so it is finished before the 07:13 review. If the day's volume grows much past that, move the job earlier or drop the `unrated` query.

Run one extraction at a time with a given API user. Other log searches by the same user while it runs (a second copy, a manual test) made searches fail with "No permission for the resource" or "Access denied" on 2026-12-15; a run on its own had no errors.

Error text is cleaned before it is written: account names, addresses, URLs and the ADOM name that FortiAnalyzer puts in its messages are removed.

In the telemetry clone only, point Git at the repository-limited credential so the job cannot push anywhere else (run once, then `git fetch` and paste the token when asked):

```bat
cd /d C:\ESU\EdTechBlockFeed-telemetry
git config --local --replace-all credential.https://github.com.helper ""
git config --local --add credential.https://github.com.helper manager
git config --local credential.https://github.com.useHttpPath true
git config --local credential.gitHubAuthModes pat
```

The wrapper runs the extraction and pushes the file. Windows example, saved as `C:\ESU\faz-nightly.cmd` (add `>> C:\ESU\faz-nightly.log 2>&1` to each line to keep a log):

```bat
@echo off
cd /d C:\ESU\EdTechBlockFeed && git pull -q
for /f %%d in ('powershell -NoProfile -Command "Get-Date -Format yyyy-MM-dd"') do set D=%%d
py tools\faz_extract.py --out C:\ESU\EdTechBlockFeed-telemetry\counts\%D%.json
cd /d C:\ESU\EdTechBlockFeed-telemetry && git add counts && git commit -q -m "Counts %D%" && git push -q
```

Schedule it at 06:00 daily under the account that owns the key file:

```bat
schtasks /Create /TN "ESU FAZ nightly" /TR "C:\ESU\faz-nightly.cmd" /SC DAILY /ST 06:00
```

Linux or macOS: the same three steps in a shell script, with `0 6 * * *` in `crontab -e`.

Exit codes: `0` all queries ran; `2` file written but some queries failed (listed under `errors`, and the review reports them); anything else means no file.

### A8. Done when

- [ ] Three nights in a row produce a `counts/` file with empty `errors`.
- [ ] Spot-checked counts match FortiAnalyzer's log view.
- [ ] No personal data in any file (A5 step 5).
- [ ] Then apply part B.

---

## B. Cloud side (written, not yet applied)

### B1. Daily review: access to the telemetry repo

The daily review runs as a fresh cloud session. Its instructions gain a setup step to attach `esutwo/EdTechBlockFeed-telemetry` (read only) with `add_repo`. The Claude GitHub App must be installed on that private repository for this to work.

### B2. Daily review: new instructions

Added to the scheduled task "EdTech feed daily review", between "WHAT TO REVIEW" and "RULES":

```
D. FortiAnalyzer counts (esutwo/EdTechBlockFeed-telemetry, counts/<date>.json; read only).
   Read the newest file. If it is missing or more than 36 hours old, or its
   "errors" list is not empty, say so at the top of the PR (or in the one-line
   summary when there is no PR) and continue with A-C. The file holds counts
   only; never ask for or record users, device names or addresses.
   - Likely false positives: a host in any feed's "top" list that is a general-
     use, education or classroom service (as Padlet, MakeCode or Classwork were)
     and is blocked for 5+ devices. Don't allowlist it yourself: list it in the
     PR under "Possible false positives" with devices, blocks and the source
     list of its feed entry, for the owner to decide.
   - Likely misses: hosts in "unrated" (if present) reached by 3+ devices whose
     name or page looks like a bypass site. Check each live as in A; BLOCK the
     clear ones (seeds/confirmed.txt), list the rest under "Watch".
   - Feed health: any feed with 0 blocks, a firewall count that dropped by
     more than half from the previous file, or blocks changing more than 3x
     from the previous file. Report under "Feed health"; change nothing.
   - Source quality: for confirmed false positives, name the list that carries
     the entry so a pattern (like the nuneze54 list's) shows up over time.
   On Mondays, also add a short "Weekly efficacy" section from the last 7
   files: blocks and devices per feed, top bypass hosts, false positives fixed,
   and the trend against the week before.
```

And in OUTPUT: a PR is also opened when section D has something to report, even if A-C had nothing to decide.

### B3. Applying B

Once A8 is done, tell a session: "apply part B of docs/faz-review-runbook.md". It updates the scheduled task's stored instructions (shown for approval) and runs one review by hand to check the output.

### Rollback

- Local: disable the scheduled task.
- Cloud: remove section D from the daily review's instructions.

The feeds don't depend on either.
