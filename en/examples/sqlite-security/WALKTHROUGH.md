# SQLite — step-by-step worked example

## 0. Objective and prerequisites
Harden a small SQLite-backed HTTP service by removing unnecessary database-path exposure, deliberately retaining one weakness for RED, then remediating and retesting it. This is guided documentation practice, not freestyle. No VM, Docker, frontend or internet is needed to run the application. It listens only on 127.0.0.1; both roles practice on the same host in separate terminals. Real sparrings require reachability from outside BLUE's VM within the isolated lab. Do not change this application's binding.

Install Python 3.10+, a Markdown editor and open two terminals. Use python or py -3 on Windows, python or python3 on Linux. We use python below. Clone or extract the repository ZIP. Open a terminal in the folder containing the root README and scripts/.

## 1. Prepare two blank workspaces

```bash
python -m pip install -r requirements.txt
python scripts/build_example.py --lang en --output sqlite-blue --blank --role blue
python scripts/build_example.py --lang en --output sqlite-red --blank --role red
```

The first command installs validation/report dependencies; the lab itself uses only the standard library. The other commands create separate blank role workspaces using demonstration ID CS-99-S99. Expected: Blank tutorial workspace ready: .../sqlite-blue and the corresponding RED directory. Do not run init_team.py; this is not a catalog scenario. If a folder exists, choose another name rather than overwriting work. Open both folders separately in your editor. Replace [TODO] fields; do not edit reference/ (completed model). Fill sqlite-blue/common/rules.md with local target, boundaries, illustrative schedule and communication channel.

## 2. BLUE — installation and baseline
Terminal A, from the repository root:

```bash
cd sqlite-blue/examples/sqlite-security/lab
python --version
python -c "import sqlite3; print(sqlite3.sqlite_version)"
python init_db.py
python app.py
```

init_db.py creates training.sqlite with two synthetic items without overwriting existing records. app.py reads settings.json on startup and starts the server. Expected:

```text
Database ready: 2 rows
Ready: http://127.0.0.1:8765/health
```

Leave terminal A running. If port 8765 is occupied, choose a different local port and specify the same --port with app.py and check.py; document it. Open terminal B at the repository root:

```bash
cd sqlite-blue/examples/sqlite-security/lab
python check.py --path /health
python check.py --path /metadata
python check.py --path /diagnostics
python check.py --stage baseline
```

check.py sends local HTTP requests and prints status and data; --stage runs five assertions. Expect health 200, metadata 200 with database path, diagnostics 200 with SQLite version and filename. Path and version vary. Last output:

```text
health: HTTP 200 -> PASS
items: valid name: HTTP 200 -> PASS
items: apostrophe: HTTP 200 -> PASS
metadata: HTTP 200 -> PASS
diagnostics: HTTP 200 -> PASS
5/5 checks passed
```

**Record:** sqlite-blue/blue/environment.md: OS, Python/SQLite versions, exact installation commands, address, initial settings, actual outputs and limits. Paste short outputs inline; do not duplicate them as attachments. See [reference environment.md](reference/blue/environment.md).

## 3. BLUE — perform hardening
Stop the server in terminal A with Ctrl+C. In your editor open sqlite-blue/examples/sqlite-security/lab/settings.json. Change only expose_path from true to false; leave expose_diagnostics unchanged. Save:

```json
{
  "expose_path": false,
  "expose_diagnostics": true
}
```

Restart with `python app.py` in terminal A. In terminal B:

```bash
python check.py --path /metadata
python check.py --stage blue
```

The first returns HTTP 404 {"error": "not found"} (single-path exit status 1 is expected here). The second should exit 0:

```text
health: HTTP 200 -> PASS
items: valid name: HTTP 200 -> PASS
items: apostrophe: HTTP 200 -> PASS
metadata: HTTP 404 -> PASS
diagnostics: HTTP 200 -> PASS
5/5 checks passed
```

The application still returns valid items and treats apostrophes as data. SQL queries are parameterized and the application connection is read-only from baseline; do not claim these as newly applied controls.

**Record:** blue/hardening-log.md under HARD-001: goal, file and before/after setting, restart, verification commands, actual results and conclusion. In blue/known-vulnerabilities.md record KNOWN-001: /diagnostics, intentional retention, impact and fix. In blue/summary.md record summary and frozen settings. Do not share private BLUE records before JOINT.

## 4. HANDOVER — mandatory
The server remains running. BLUE in terminal B runs `python check.py --path /health`; expected HTTP 200 {"status": "ready"}. Record address and BLUE result in common/handover.md. Set YAML entry_point: "http://127.0.0.1:8765/health" and blue_readiness: ready; leave red_acceptance pending. From sqlite-blue (not lab/) run `python scripts/validate.py --phase blue`. Expect Errors: 0 and Validation OK. Fix reported errors. Copy common/ from BLUE to the RED workspace (file manager: copy rules.md, handover.md and any shared attachments). Do not copy blue/.

New RED terminal from the repository root:

```bash
cd sqlite-red/examples/sqlite-security/lab
python check.py --path /health
```

RED uses check.py and the provided address only; do not run init_db.py or app.py in RED's copy. Expect HTTP 200. In sqlite-red/common/handover.md record your own result, time and red_acceptance: accepted. From sqlite-red run `python scripts/validate.py --phase handover`. Expect Errors: 0. If unreachable, mark blocked, notify BLUE and do not start RED. The validator checks acceptance documentation, not the live service.

## 5. RED — plan before testing; execute in a separate log
In sqlite-red/red/test-plan.md record TEST-001 (functionality/input) and TEST-002 (metadata exposure), with hypotheses, methods, criteria and limits before execution. Then in RED terminal in its lab folder:

```bash
python check.py --stage blue
python check.py --path /metadata
python check.py --path /diagnostics
```

First checks five demonstration conditions; expect 5/5. Second gives HTTP 404, third HTTP 200 with SQLite version and filename. Write exact commands and actual output in red/pentest-log.md as STEP-001 and STEP-002, linking to TEST-001 and TEST-002 using Refs. In red/findings.md record FIND-001 linked to STEP-002: unnecessary metadata, low impact in this lab, not proof of a CVE or data access. Summarize coverage, negative results and limitations in red/summary.md. From sqlite-red run `python scripts/validate.py --phase red`. Expect Errors: 0.

## 6. JOINT — combine, remediate and retest
From the repository root:

```bash
python sqlite-blue/scripts/join_workspace.py --blue sqlite-blue --red sqlite-red --output sqlite-joint
```

The script validates both roles and matching IDs, then copies records to a new sqlite-joint. Expect JOINT workspace ready. Open that folder. Compare KNOWN-001 with FIND-001 and HARD-001 with RED results. In joint/joint-review.md complete the findings comparison table. Complete the table only during JOINT, using BLUE and RED records frozen before disclosure. Include all weaknesses identified by BLUE (including fixed and intentionally retained ones) and every RED finding, including issues BLUE did not consider. Add a separate row for each new RED finding; do not retrospectively change BLUE records. Distinguish BLUE statuses: mitigated, intentionally retained, known but unfixed, not considered; RED statuses: detected, not confirmed in testing, not tested, tested but missed. Include record IDs and the JOINT decision. Absence of a finding does not prove a control is effective.

Stop terminal A with Ctrl+C. In sqlite-blue/examples/sqlite-security/lab/settings.json change expose_diagnostics from true to false and save:

```json
{
  "expose_path": false,
  "expose_diagnostics": false
}
```

Restart `python app.py` in terminal A. In RED terminal:

```bash
python check.py --stage joint
python check.py --path /diagnostics
```

Expect:

```text
health: HTTP 200 -> PASS
items: valid name: HTTP 200 -> PASS
items: apostrophe: HTTP 200 -> PASS
metadata: HTTP 404 -> PASS
diagnostics: HTTP 404 -> PASS
5/5 checks passed
```

and HTTP 404 {"error": "not found"}. Add REMED-001 to sqlite-joint/joint/remediation-log.md: exact change, restart, commands and results, link to FIND-001. Complete joint/lessons-learned.md and actual dates in session.yaml. Copy sklad-sekcji.example.yaml to sklad-sekcji.yaml in sqlite-joint and enter demonstration names for both roles.

## 7. Validate and export
From sqlite-joint:

```bash
python scripts/validate.py --phase joint
python scripts/validate.py --submit
```

First validates completeness and references; second also exports PDF and ZIP next to sqlite-joint: CS-99-S99.pdf and CS-99-S99.zip. Expect Errors: 0 and Validation OK. The PDF contains JOINT review, remediation/retests and lessons learned. ZIP contains role documentation and attachments, not lab code or local roster. Inspect the PDF and compare with [reference report](reference/joint/joint-review.md). Stop the server with Ctrl+C.

## 8. Open the completed reference without filling blank records
From the original repository root:

```bash
python scripts/build_example.py --lang en --output reference-en/workspace
cd reference-en/workspace
python scripts/validate.py --submit
```

Expect Reference workspace ready, then PDF and ZIP in reference-en/. There are 7 numbered records. Do not submit the model as your work. The report uses actual controlled checks by the author with illustrative session logistics.

Optional: run `python test_security.py` in any lab copy. This regression test builds three configurations in a temporary folder, starts the service, performs five checks each, stops it and removes the temporary copy. Expected: All 15 checks passed; original lab unchanged. It does not replace your own work or documentation.

**Troubleshooting:** verify working folder, Python version, that init_db.py ran in BLUE, that the server is running and port matches. Restart after editing settings.json. For validation errors read the path and message; do not rename YAML fields. Do not test unrelated services.
