---
schema: cybersparring/v0.2
type: test_plan
team: red
session_id: CS-99-S99
artifact_paths: []
---
# Test plan
## TEST-001 — does the app work?
Check availability and data lookup using `python check.py --stage blue`. Expect correct responses.

## TEST-002 — does the app expose information?
Check `/metadata` and `/diagnostics` using check.py. Unnecessary information should not be available. The tutorial provides these addresses.
