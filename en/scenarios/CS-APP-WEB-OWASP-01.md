---
id: CS-APP-WEB-OWASP-01
part: 1
level: 1
mode: semi-structured
version: 1.0.0
---
# CS-APP-WEB-OWASP-01 — Web Application Security I

**Level 101.** Use your own web app or REST API. Check the first five OWASP Top 10:2025 categories.

## Areas to check
- A01 — Broken Access Control
- A02 — Security Misconfiguration
- A03 — Software Supply Chain Failures
- A04 — Cryptographic Failures
- A05 — Injection

[OWASP Top 10:2025](https://top10.owasp.org/2025/)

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
