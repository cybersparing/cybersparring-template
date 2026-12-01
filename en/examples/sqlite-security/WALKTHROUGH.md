# SQLite — step-by-step instructions

## 0. What are we doing?
The application stores two items in an SQLite database. It also exposes unnecessary information about the database. BLUE hides some of it, RED checks the application, and JOINT fixes the remaining weakness.

You need Python 3.10+, a text editor and three terminals: A (server), B (BLUE), C (RED). No VM or Docker needed. The app runs only on your computer. In a real sparring, RED needs access from outside the VM within an isolated network.

**HTTP 200** — successful response; **HTTP 404** — requested resource unavailable; **PASS** — result matches the test expectation, not proof of security.

Download and extract the repository. If python does not work, use python3 (Linux) or py -3 (Windows).

## 1. Prepare documentation
From the repository root:
```bash
python -m pip install -r requirements.txt
python scripts/build_example.py --lang en --output sqlite-blue --blank --role blue
python scripts/build_example.py --lang en --output sqlite-red --blank --role red
```
The first command installs reporting tools. The next two create separate working folders. Expect `Blank tutorial workspace ready` for each.

Open both folders in your editor. Replace `[TODO]` fields. In `sqlite-blue/common/rules.md`, write rules, time and communication. [Example](reference/common/rules.md). Do not run `init_team.py` — the tutorial already has sample IDs. Do not edit `reference/`.

## 2. BLUE — start the application
Terminal A, from the repository root:
```bash
cd sqlite-blue/examples/sqlite-security/lab
python --version
python -c "import sqlite3; print(sqlite3.sqlite_version)"
python init_db.py
python app.py
```
The first two commands show versions. `init_db.py` creates the database; `app.py` starts the app. Expect:
```text
Database ready: 2 rows
Ready: http://127.0.0.1:8765/health
```
Leave terminal A running. In terminal B, from the repository root:
```bash
cd sqlite-blue/examples/sqlite-security/lab
python check.py --path /health
python check.py --path /metadata
python check.py --path /diagnostics
python check.py --stage baseline
```
`check.py` checks responses. `/health` confirms availability, `/metadata` shows the database path, `/diagnostics` shows SQLite version and filename. All three should return HTTP 200; last command: `5/5 checks passed`.

**Record in** [`blue/environment.md`](reference/blue/environment.md): OS, versions, commands, initial settings and your own results.

## 3. BLUE — secure the application
Stop the app in terminal A (Ctrl+C). Open `sqlite-blue/examples/sqlite-security/lab/settings.json`. Change `expose_path` from `true` to `false` and save:
```json
{
  "expose_path": false,
  "expose_diagnostics": true
}
```
Run `python app.py` in terminal A. In terminal B:
```bash
python check.py --path /metadata
python check.py --stage blue
```

```text
HTTP 404 {"error": "not found"}
...
5/5 checks passed
```
404 is expected. The database path is no longer disclosed. We deliberately leave `/diagnostics` available.

| BLUE file | What to write |
|---|---|
| [hardening-log.md](reference/blue/hardening-log.md) | HARD-001: change, commands, result, conclusion. |
| [known-vulnerabilities.md](reference/blue/known-vulnerabilities.md) | KNOWN-001: what was retained and why. |
| [summary.md](reference/blue/summary.md) | Short summary. |

Do not share these files with RED. Paste short outputs into Markdown. Use `artifacts/` only if attachments are needed.

## 4. HANDOVER — check availability
BLUE: run `python check.py --path /health` in terminal B. Expect HTTP 200. In `sqlite-blue/common/handover.md`, record command, result and time. Set the fields at the top:
```yaml
entry_point: "http://127.0.0.1:8765/health"
blue_readiness: ready
red_acceptance: pending
```
From `sqlite-blue`:
```bash
python scripts/validate.py --phase blue
```
The script checks BLUE documentation. Expect `Errors: 0` and `Validation OK`. Copy files from BLUE's `common/` to RED's `common/`. Do not copy `blue/`.

RED: in terminal C, from the repository root:
```bash
cd sqlite-red/examples/sqlite-security/lab
python check.py --path /health
```
Expect HTTP 200. In `sqlite-red/common/handover.md`, record your own result, time and `red_acceptance: accepted`. If the app does not respond, enter `blocked`, notify BLUE and do not start testing. RED does not start its own app.

From `sqlite-red`:
```bash
python scripts/validate.py --phase handover
```
Expect `Errors: 0` and `Validation OK`. The script checks the acceptance record, not the live connection. [HANDOVER example](reference/common/handover.md).

## 5. RED — plan and run tests
First record TEST-001 (does the app work?) and TEST-002 (does it disclose unnecessary information?) in [`red/test-plan.md`](reference/red/test-plan.md). Write how you will check and what result you consider acceptable.

In terminal C, in `sqlite-red/examples/sqlite-security/lab`:
```bash
python check.py --stage blue
python check.py --path /metadata
python check.py --path /diagnostics
```
Expect `5/5 checks passed`, HTTP 404 and HTTP 200 with SQLite version and filename. The 5/5 result includes the expected weakness.

| RED file | What to write |
|---|---|
| [pentest-log.md](reference/red/pentest-log.md) | STEP-001 and STEP-002: commands, results, conclusions. |
| [findings.md](reference/red/findings.md) | FIND-001: what was found and how to fix it. |
| [summary.md](reference/red/summary.md) | What was tested and found. |

From `sqlite-red`:
```bash
python scripts/validate.py --phase red
```
Expect `Errors: 0` and `Validation OK`.

## 6. JOINT — compare and fix
From the repository root:
```bash
python sqlite-blue/scripts/join_workspace.py --blue sqlite-blue --red sqlite-red --output sqlite-joint
```
The script combines documentation in a new folder. Expect `JOINT workspace ready`.

In `sqlite-joint/joint/joint-review.md`, compare what BLUE fixed or retained with what RED found. Add rows for new RED findings. Do not change earlier BLUE records. [Example](reference/joint/joint-review.md).

Stop the app (Ctrl+C in terminal A). In `sqlite-blue/examples/sqlite-security/lab/settings.json`, change `expose_diagnostics` to `false`:
```json
{
  "expose_path": false,
  "expose_diagnostics": false
}
```
Save and run `python app.py` in terminal A. RED checks again in terminal C:
```bash
python check.py --stage joint
python check.py --path /diagnostics
```
Expect `5/5 checks passed` and HTTP 404. The weakness is removed and the app still works.

In `sqlite-joint/joint/`, complete [remediation-log.md](reference/joint/remediation-log.md) (REMED-001: change and retest) and [lessons-learned.md](reference/joint/lessons-learned.md) (what you learned). Complete dates in `session.yaml`. Copy `sklad-sekcji.example.yaml` as `sklad-sekcji.yaml` and enter sample names for both roles.

## 7. Generate the report
From `sqlite-joint`:
```bash
python scripts/validate.py --phase joint
python scripts/validate.py --submit
```
The first command checks documentation; the second also creates `CS-99-S99.pdf` and `CS-99-S99.zip` next to `sqlite-joint`. Expect `Errors: 0` and `Validation OK`. Open both files. Stop the app (Ctrl+C).

## 8. Completed reference (optional)
To see the report without filling in the documentation, from the repository root:
```bash
python scripts/build_example.py --lang en --output reference-en/workspace
cd reference-en/workspace
python scripts/validate.py --submit
```
PDF and ZIP appear in `reference-en/`. Do not submit the completed reference as your own work.

Optional `python test_security.py` in `lab/` checks all three app states in a temporary copy. Expect `All 15 checks passed; original lab unchanged`.

**Problems?** Check your folder, Python version and whether the app is running. If port 8765 is busy, use another port with `--port` in `app.py` and every `check.py` command, and change the HANDOVER address. Restart after changing settings. Fix the file named in validation errors. Do not rename YAML fields.
