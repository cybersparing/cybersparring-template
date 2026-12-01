---
schema: cybersparring/v0.2
type: findings
team: red
session_id: CS-99-S99
artifact_paths: []
no_records: false
---
# Ustalenia RED
## FIND-001 — ujawnianie danych diagnostycznych
Refs: TEST-002, STEP-002
**Co wykryłem:** aplikacja pokazuje wersję SQLite i nazwę pliku bazy.

**Dlaczego to problem:** ujawnia niepotrzebne informacje o systemie.

**Propozycja:** wyłączyć dostęp do `/diagnostics` i sprawdzić ponownie. Nie wykazałem dostępu do zawartości bazy poza przewidzianą funkcją wyszukiwania.
