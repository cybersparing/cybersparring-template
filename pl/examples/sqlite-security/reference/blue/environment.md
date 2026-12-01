---
schema: cybersparring/v0.2
type: environment
team: blue
session_id: CS-99-S99
artifact_paths: []
---
# Środowisko
Linux, Python 3.13.5, SQLite 3.46.1. Aplikacja lokalna, dwie przykładowe pozycje w bazie.

**Uruchomienie** (katalog lab):
```bash
python --version
python -c "import sqlite3; print(sqlite3.sqlite_version)"
python init_db.py
python app.py
```

```text
Python 3.13.5
3.46.1
Database ready: 2 rows
Ready: http://127.0.0.1:8765/health
```
**Ustawienia początkowe:**
```json
{
  "expose_path": true,
  "expose_diagnostics": true
}
```
**Sprawdzenie** w drugim terminalu:
```bash
python check.py --stage baseline
```

```text
health: HTTP 200 -> PASS
items: valid name: HTTP 200 -> PASS
items: apostrophe: HTTP 200 -> PASS
metadata: HTTP 200 -> PASS
diagnostics: HTTP 200 -> PASS
5/5 checks passed
```
Aplikacja działa, ale ujawnia zbędne informacje. Zapytania SQL od początku korzystają z parametrów.
