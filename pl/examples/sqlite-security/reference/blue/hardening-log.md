---
schema: cybersparring/v0.2
type: hardening_log
team: blue
session_id: CS-99-S99
artifact_paths: []
---
# Dziennik hardeningu
## HARD-001 — wyłączenie ujawniania ścieżki bazy
Cel: usunięcie zbędnego ujawniania informacji bez utraty funkcjonalności. Stan przed: metadata HTTP 200 (environment.md). Zatrzymano serwer, w settings.json zmieniono expose_path: true na false, pozostawiono expose_diagnostics: true. Zapisano plik i uruchomiono:
```bash
python app.py
```
Weryfikacja z drugiego procesu:
```bash
python check.py --path /metadata
python check.py --stage blue
```
Oczekiwano 404 dla metadata oraz zachowanej funkcjonalności. Uzyskano:
```text
HTTP 404 {"error": "not found"}
health: HTTP 200 -> PASS
items: valid name: HTTP 200 -> PASS
items: apostrophe: HTTP 200 -> PASS
metadata: HTTP 404 -> PASS
diagnostics: HTTP 200 -> PASS
5/5 checks passed
```
Wniosek: zmiana skuteczna dla sprawdzonych interfejsów. Nie potwierdza pełnego bezpieczeństwa SQLite. Wersja i nazwa pliku nadal dostępne celowo (KNOWN-001).
