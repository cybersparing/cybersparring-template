---
schema: cybersparring/v0.2
type: findings
team: red
session_id: CS-99-S99
artifact_paths: []
no_records: false
---
# Ustalenia RED
## FIND-001 — dostępne informacje diagnostyczne
Refs: TEST-002, STEP-002
Potwierdzony fakt: /diagnostics HTTP 200 z wersją i nazwą bazy (surowy wynik w STEP-002). Ryzyko niskie w tym izolowanym środowisku; pewność wysoka co do ujawnienia, nie oceniano możliwości wykorzystania w innym systemie. Rekomendacja: wyłączyć endpoint, zweryfikować 404 i zachowaną funkcjonalność. Nie przypisujemy CVE.
