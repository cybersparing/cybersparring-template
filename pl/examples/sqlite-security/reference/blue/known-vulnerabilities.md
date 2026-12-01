---
schema: cybersparring/v0.2
type: known_vulnerabilities
team: blue
session_id: CS-99-S99
artifact_paths: []
no_records: false
---
# Prywatny rejestr BLUE
## KNOWN-001 — zbędne dane diagnostyczne
Celowo pozostawione: tak. expose_diagnostics: true; /diagnostics zwraca wersję SQLite i nazwę pliku. Uzasadnienie: pokazać wykrycie i późniejszą naprawę. Niski wpływ w izolowanym labie; nie dowód CVE. Plan naprawy: expose_diagnostics: false i restart. Nie ujawniać RED przed JOINT. Konfiguracja zamrożona po HARD-001.
