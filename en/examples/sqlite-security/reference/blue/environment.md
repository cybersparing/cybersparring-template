---
schema: cybersparring/v0.2
type: environment
team: blue
session_id: CS-99-S99
artifact_paths: []
---
# Environment and baseline
Linux, Python 3.13.5, SQLite 3.46.1. Code in lab/, synthetic data, loopback HTTP. From lab:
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
Initial settings:
```json
{
  "expose_path": true,
  "expose_diagnostics": true
}
```
From another process:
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
Path and library-version exposure are unnecessary. Parameterized query and read-only connection existed from baseline. A copy of code/settings allows recovery; no VM used.
