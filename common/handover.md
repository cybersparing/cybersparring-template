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

Bez sekretów i prywatnych informacji BLUE.

W YAML wpisz rzeczywisty `entry_point`, ustaw `blue_readiness: ready` dopiero po weryfikacji BLUE, a `red_acceptance: accepted` dopiero po niezależnym odbiorze RED. W przeciwnym razie użyj `pending` lub `blocked`.
