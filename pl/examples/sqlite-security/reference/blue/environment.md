---
schema: cybersparring/v0.2
type: environment
team: blue
session_id: CS-99-S99
artifact_paths: []
---
# Środowisko i stan początkowy
Linux, Python 3.13.5, SQLite 3.46.1. Kod w lab/, dane syntetyczne, aplikacja HTTP na loopback. W katalogu lab:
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
Początkowe ustawienia:
```json
{
  "expose_path": true,
  "expose_diagnostics": true
}
```
W osobnym procesie:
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
Ujawniana ścieżka i wersja biblioteki są zbędne. Zapytanie parametryzowane oraz połączenie read-only istniały od początku. Kopia kodu i ustawień pozwala odtworzyć stan; VM nie jest używana.
