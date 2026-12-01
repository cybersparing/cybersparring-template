---
schema: cybersparring/v0.2
type: known_vulnerabilities
team: blue
session_id: CS-99-S99
artifact_paths: []
no_records: false
---
# Private BLUE record
## KNOWN-001 — unnecessary diagnostic metadata
Intentionally retained: yes. expose_diagnostics: true; /diagnostics returns SQLite version and filename. Rationale: demonstrate detection and later remediation. Low impact in isolated lab; not evidence of a CVE. Fix: expose_diagnostics: false and restart. Do not disclose to RED until JOINT. Settings frozen after HARD-001.
