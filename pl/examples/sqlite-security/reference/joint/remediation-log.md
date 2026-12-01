---
schema: cybersparring/v0.2
type: remediation_log
team: joint
session_id: CS-99-S99
artifact_paths: []
no_records: false
---
# Naprawa i ponowny test
## REMED-001 — ukrycie danych diagnostycznych
Refs: FIND-001, KNOWN-001
BLUE zatrzymał aplikację (Ctrl+C), zmienił expose_diagnostics z true na false w settings.json, zapisał i uruchomił:
```bash
python app.py
```
RED sprawdził ponownie. Oczekiwano 5/5 i HTTP 404.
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
**Wniosek:** dane diagnostyczne ukryte, aplikacja działa.
