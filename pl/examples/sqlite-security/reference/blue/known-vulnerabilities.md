---
schema: cybersparring/v0.2
type: known_vulnerabilities
team: blue
session_id: CS-99-S99
artifact_paths: []
no_records: false
---
# Pozostawione słabości
## KNOWN-001 — informacje diagnostyczne
`/diagnostics` pokazuje wersję SQLite i nazwę pliku. Celowo pozostawiłem tę słabość, aby RED mógł ją wykryć. Naprawa: wyłączyć expose_diagnostics i uruchomić aplikację ponownie.
