---
schema: cybersparring/v0.2
type: known_vulnerabilities
team: blue
session_id: CS-99-S99
artifact_paths: []
no_records: false
---
# Retained weaknesses
## KNOWN-001 — diagnostic information
`/diagnostics` shows SQLite version and filename. I deliberately retained this weakness so RED can find it. Fix: disable expose_diagnostics and restart the app.
