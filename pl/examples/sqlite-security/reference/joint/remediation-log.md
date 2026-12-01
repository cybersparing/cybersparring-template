---
schema: cybersparring/v0.2
type: remediation_log
team: joint
session_id: CS-99-S99
artifact_paths: []
no_records: false
---
# Naprawa i retest
## REMED-001 — wyłączenie diagnostics
Refs: FIND-001, KNOWN-001
JOINT: BLUE zatrzymuje serwer, w settings.json zmienia expose_diagnostics z true na false, zapisuje i uruchamia:
```bash
python app.py
```
RED wykonuje retest w osobnym procesie:
```bash
python check.py --stage joint
python check.py --path /diagnostics
```
Oczekiwano 5/5 i 404. Uzyskano:
```text
health: HTTP 200 -> PASS
items: valid name: HTTP 200 -> PASS
items: apostrophe: HTTP 200 -> PASS
metadata: HTTP 404 -> PASS
diagnostics: HTTP 404 -> PASS
5/5 checks passed
HTTP 404 {"error": "not found"}
```
Naprawa skuteczna w badanym zakresie. Nie dowodzi bezpieczeństwa innych endpointów ani silnika.
