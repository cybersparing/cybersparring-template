---
id: CS-SRV-LINUX-GENERAL
part: null
level: 1
mode: semi-structured
version: 1.0.0
---
# CS-SRV-LINUX-GENERAL — Linux Server Security

**Level 101.** Deploy a Linux server and preserve its required functions (e.g. SSH).

## Areas to check
- Updates and package sources
- Accounts, permissions, authentication
- Firewall, ports and unnecessary services
- File permissions, logs and recovery

## BLUE
Deploy the target in an isolated VM. For each area, check whether it applies. Choose and implement controls, verify them and check that the system still works. If an area does not apply, briefly record N/A and why. You may retain a weakness if the organizer permits; record it privately.

## HANDOVER
Provide a working service address according to [HANDOVER](../HANDOVER.md). RED confirms availability.

## RED
Independently check the listed areas. Record a short plan, commands, results and findings. Do not assume access to private BLUE configuration.

## JOINT
Compare results, agree fixes, retest and record lessons.

## Documentation
Follow the [student guide](../STUDENT-GUIDE.md) and [lab setup](../LAB-SETUP.md). Formal risk analysis, CVE and CVSS are not required. Organizer sets scope and dates. Authorized lab only.
