---
schema: cybersparring/v0.1
type: hardening
team: blue
id: HARD-001
session_id: CS-99-S99
target_id: SRV-001
component: application
status: completed
verified: true
related_test_ids: [TEST-001]
---
# Ograniczenie ujawniania ścieżki
Baseline: /metadata HTTP 200. Profil blue: wyłączenie endpointu, oczekiwany 404. /items nadal zwraca rekord. Parametryzacja zapytań istnieje już w baseline; nie przypisujemy jej zmianie. Dowód do odtworzenia: test_security.py.
