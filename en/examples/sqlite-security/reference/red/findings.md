---
schema: cybersparring/v0.2
type: findings
team: red
session_id: CS-99-S99
artifact_paths: []
no_records: false
---
# RED findings
## FIND-001 — diagnostic information exposure
Refs: TEST-002, STEP-002
**What I found:** the app exposes SQLite version and database filename.

**Why it matters:** unnecessary information about the system is disclosed.

**Suggested fix:** disable `/diagnostics` and check again. I did not demonstrate database access beyond the intended lookup function.
