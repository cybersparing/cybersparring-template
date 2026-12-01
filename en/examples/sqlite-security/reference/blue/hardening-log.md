---
schema: cybersparring/v0.2
type: hardening_log
team: blue
session_id: CS-99-S99
artifact_paths: []
---
# Hardening
## HARD-001 — hide database path
**Goal:** stop exposing the database path.

**Change:** stopped the app (Ctrl+C), changed expose_path from true to false in settings.json. Left expose_diagnostics unchanged. Saved and started:
```bash
python app.py
```
**Check:** expect 404 and a working app.
```bash
python check.py --path /metadata
python check.py --stage blue
```

```text
HTTP 404 {"error": "not found"}
health: HTTP 200 -> PASS
items: valid name: HTTP 200 -> PASS
items: apostrophe: HTTP 200 -> PASS
metadata: HTTP 404 -> PASS
diagnostics: HTTP 200 -> PASS
5/5 checks passed
```
**Conclusion:** database path hidden; app still works.
