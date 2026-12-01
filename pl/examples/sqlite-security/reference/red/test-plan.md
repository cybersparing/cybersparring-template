---
schema: cybersparring/v0.2
type: test_plan
team: red
session_id: CS-99-S99
artifact_paths: []
---
# Plan RED — wzorzec przed testami
## TEST-001 — dostępność i funkcjonalność
Hipoteza: funkcjonalność mogła ucierpieć podczas hardeningu. Metoda: lokalne żądania HTTP w check.py, health, poprawna nazwa i nazwa z apostrofem. Kryterium: 200 i prawidłowe dane, apostrof nie powoduje błędu. Nie obejmuje wszystkich wejść.
## TEST-002 — ujawnianie informacji
Hipoteza: zbędne endpointy mogą ujawniać metadane. Metoda: check.py --path dla dwóch jawnych endpointów samouczka. Kryterium bezpieczeństwa: brak zbędnych danych (404). Nie jest to rozpoznanie freestyle ani analiza CVE.
