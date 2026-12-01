---
schema: cybersparring/v0.2
type: test_plan
team: red
session_id: CS-99-S99
artifact_paths: []
---
# Plan testów
## TEST-001 — czy aplikacja działa?
Sprawdzę dostępność i wyszukiwanie danych poleceniem `python check.py --stage blue`. Oczekuję poprawnych odpowiedzi.

## TEST-002 — czy aplikacja ujawnia informacje?
Sprawdzę `/metadata` i `/diagnostics` za pomocą check.py. Zbędne informacje nie powinny być dostępne. W samouczku adresy są podane.
