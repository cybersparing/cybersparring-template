---
schema: cybersparring/v0.1
type: handover
team: info
id: HANDOVER-001
session_id: CS-XXXX
entry_point: null
blue_readiness: pending
red_acceptance: pending
---
# HANDOVER

| Field | Value |
|---|---|
| Target ID | SRV-001 |
| Entry point (IP/URL) | See YAML / patrz YAML |
| Connectivity | |
| BLUE readiness | See YAML / patrz YAML |
| RED acceptance | See YAML / patrz YAML |
| Verification time/result | |

No secrets or private BLUE information.

Set YAML `entry_point` to the actual address, `blue_readiness: ready` only after BLUE verification, and `red_acceptance: accepted` only after RED independently confirms access. Otherwise use `pending` or `blocked`.
