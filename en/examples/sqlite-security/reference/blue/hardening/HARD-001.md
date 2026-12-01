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
# Reduce path disclosure
Baseline: /metadata HTTP 200. Blue profile disables endpoint, expected 404. /items still returns a record. Query parameterization already exists in baseline; it is not credited as a change. Reproducible evidence: test_security.py.
