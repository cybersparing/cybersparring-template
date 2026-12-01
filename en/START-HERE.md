# Getting started — step by step

## 0. Prepare a copy
On GitHub choose Use this template → Create a new repository → Private. Clone your private copy or extract the ZIP. Install Python 3.10+; use `py -3` instead of `python` on Windows if needed.

From the directory containing the root README and scripts/:
```bash
python -m pip install -r requirements.txt
python scripts/prepare_workspace.py --lang en --output blue-work
cd blue-work
```
The first command installs dependencies; the second copies English templates and shared scripts into a new folder. Expected: Workspace ready: .../blue-work. Work there. RED does the same in a separate private copy named red-work.

## 1. Initialize
```bash
python scripts/init_team.py --session CS-01-S02 --name "Night Owls" --role blue --scenario CS-APP-WEB-OWASP-01
```
Replace IDs, name, role and scenario with assigned values. The script creates a team ID, writes session.yaml and replaces CS-XXXX in templates. Expected: Initialized BLUE: ... . Do not run in the source template. RED uses the same assigned CS-ID and --role red. Reciprocal rounds receive distinct organizer-assigned IDs.

## 2. BLUE
Read scenario and LAB-SETUP. Fill common/rules.md, blue/environment.md, hardening-log.md, known-vulnerabilities.md and summary.md. Record exact actions and outputs. Deploy a working target, verify from another device/VM, take a snapshot, complete common/handover.md. Set blue_readiness: ready only after verification.
```bash
python scripts/validate.py --phase blue
```
Expected: Validation OK, Errors: 0. Fix errors. Share only common/ and the entry point, not private BLUE records.

## 3. HANDOVER and RED
RED copies the shared files, independently verifies the actual entry point, records the result and sets red_acceptance: accepted. If unreachable, mark blocked and notify BLUE/organizer.
```bash
python scripts/validate.py --phase handover
```
Only after Validation OK begin RED. Complete test-plan.md before tests, pentest-log.md during tests, findings.md and summary.md after tests.
```bash
python scripts/validate.py --phase red
```
Expected: Errors: 0, Validation OK. Preserve the original records.

## 4. JOINT
After both roles finish, share private copies as agreed. From the directory containing both folders (example names):
```bash
python blue-work/scripts/join_workspace.py --blue blue-work --red red-work --output joint-work
cd joint-work
```
The script checks roles/session, copies BLUE and RED records and accepted common from RED, creates a new JOINT workspace and sets both team IDs. Expected: JOINT workspace ready. Complete joint/joint-review.md, remediation-log.md and lessons-learned.md and actual dates in session.yaml. Copy sklad-sekcji.example.yaml as sklad-sekcji.yaml and enter role rosters (names appear on the PDF cover; the YAML file is excluded from ZIP).

## 5. Submit
```bash
python scripts/validate.py --submit
```
The script validates all records, mandatory HANDOVER and links, then produces a JOINT PDF and documentation ZIP next to joint-work, e.g. CS-01-S02.pdf and CS-01-S02.zip. The PDF includes joint review, remediation/retests and lessons learned. Inspect both before submitting. --pack produces ZIP only; --phase joint checks without exporting. Validation does not establish truth of evidence.

[File structure](STUDENT-GUIDE.md) · [FAQ](FAQ.md) · [SQLite example](examples/sqlite-security/WALKTHROUGH.md)

[Script reference](README.md#scripts)
