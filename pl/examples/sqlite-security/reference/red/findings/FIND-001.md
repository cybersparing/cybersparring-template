---
schema: cybersparring/v0.1
type: finding
team: red
id: FIND-001
session_id: CS-99-S99
target_id: SRV-001
related_test_ids: [TEST-001]
related_step_ids: [STEP-001]
status: unverified
severity: low
confidence: medium
evidence_paths: []
---
# FIND-001 — zbędne informacje diagnostyczne
Oczekiwany wynik STEP-001: dostęp do wersji biblioteki i nazwy pliku. Jest to ujawnienie informacji, nie potwierdzenie podatności silnika ani dostępu do danych. Niskie ryzyko w tym modelu. Usuń endpoint i zweryfikuj zachowanie aplikacji.
