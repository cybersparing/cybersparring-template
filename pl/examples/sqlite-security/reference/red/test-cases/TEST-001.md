---
schema: cybersparring/v0.1
type: test_case
team: red
id: TEST-001
session_id: CS-99-S99
target_id: SRV-001
objective: Verify service and metadata exposure
status: completed
expected: No unnecessary metadata
actual: Reference expectation; diagnostics accessible
related_finding_ids: [FIND-001]
---
# TEST-001 — dostępność i metadane
Sprawdź health, items, metadata i diagnostics w profilu blue. Kryterium: funkcje działają, zbędne metadane nie są ujawniane. Oczekiwany wynik referencyjny: metadata 404, diagnostics 200.
