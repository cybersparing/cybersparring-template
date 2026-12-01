---
schema: cybersparring/v0.2
type: remediation_log
team: joint
session_id: CS-99-S99
artifact_paths: []
no_records: false
---
# Fix and retest
## REMED-001 — hide diagnostic information
Refs: FIND-001, KNOWN-001
BLUE stopped the app (Ctrl+C), changed expose_diagnostics from true to false in settings.json, saved and started:
```bash
python app.py
```
RED checked again. Expected 5/5 and HTTP 404.
```bash
python check.py --stage joint
python check.py --path /diagnostics
```

```text
health: HTTP 200 -> PASS
items: valid name: HTTP 200 -> PASS
items: apostrophe: HTTP 200 -> PASS
metadata: HTTP 404 -> PASS
diagnostics: HTTP 404 -> PASS
5/5 checks passed
HTTP 404 {"error": "not found"}
```
**Conclusion:** diagnostic information hidden; app works.
