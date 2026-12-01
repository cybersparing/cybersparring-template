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
# TEST-001 — availability and metadata
Check health, items, metadata and diagnostics in blue profile. Criterion: functionality retained and unnecessary metadata not disclosed. Expected reference result: metadata 404, diagnostics 200.
