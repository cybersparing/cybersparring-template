# HANDOVER — technical acceptance
BLUE deploys a working VM, configures persistent networking and automatic service startup, checks the entry point from another machine and creates a recovery snapshot. Share only target ID, IP or URL and necessary connectivity details using [handover record](common/handover.md). Use a separate secure channel for temporary credentials if needed. No private hardening records, intentional weaknesses or flags.

RED independently verifies the entry point from the actual test environment. BLUE resolves any connectivity problem before RED starts. Initial unavailability is not a pentest finding. Record acceptance and freeze the target and BLUE notes until JOINT.

Internal Network and Host-only do not span physical hosts. Use an organizer-approved isolated shared lab or transfer the VM securely (e.g. OVA), import into an isolated network and verify again. VM transfer may reveal internals; respect black-box rules. Never expose vulnerable VMs publicly.

Freestyle has no prescribed test list; common Rules of Engagement always apply. HANDOVER is technical acceptance, not a test plan.

## Mandatory HANDOVER

**Mandatory gate in every scenario and mode.** RED must not start testing before BLUE provides a working target and RED confirms connectivity. If the target is missing or unreachable, mark the round BLOCKED, notify BLUE and the organizer, and resume only after successful acceptance. RED is not responsible for deploying or repairing BLUE's target.
