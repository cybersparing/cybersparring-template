---
schema: cybersparring/v0.2
type: hardening_log
team: blue
session_id: CS-99-S99
artifact_paths: []
---
# Hardening
## HARD-001 — ukrycie ścieżki bazy
**Cel:** przestać ujawniać ścieżkę bazy.

**Zmiana:** zatrzymałem aplikację (Ctrl+C), w settings.json zmieniłem expose_path z true na false. Zostawiłem expose_diagnostics bez zmian. Zapisałem plik i uruchomiłem:
```bash
python app.py
```
**Sprawdzenie:** oczekuję 404 i działającej aplikacji.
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
**Wniosek:** ścieżka bazy jest ukryta, aplikacja nadal działa.
