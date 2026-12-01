---
schema: cybersparring/v0.2
type: remediation_log
team: joint
session_id: CS-99-S99
artifact_paths: []
no_records: false
---
# Remediation and retest
## REMED-001 — disable diagnostics
Refs: FIND-001, KNOWN-001
JOINT: BLUE stops service, changes expose_diagnostics from true to false in settings.json, saves and starts:
```bash
python app.py
```
RED retests from a separate process:
```bash
python check.py --stage joint
python check.py --path /diagnostics
```
Expected 5/5 and 404. Obtained:
```text
health: HTTP 200 -> PASS
items: valid name: HTTP 200 -> PASS
items: apostrophe: HTTP 200 -> PASS
metadata: HTTP 404 -> PASS
diagnostics: HTTP 404 -> PASS
5/5 checks passed
HTTP 404 {"error": "not found"}
```
Fix effective within tested scope. Does not establish security of other interfaces or the engine.
