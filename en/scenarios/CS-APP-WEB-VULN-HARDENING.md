---
id: CS-APP-WEB-VULN-HARDENING
taxonomy: [APP, WEB, VULN, HARDENING]
part: null
level: 1
mode: semi-structured
red_mode: freestyle
version: 1.0.0
---
# CS-APP-WEB-VULN-HARDENING — Hardened-DVWA-App

## Objective
Deploy and harden a deliberately vulnerable web application of your choice (e.g. DVWA, Juice Shop or WebGoat) in an isolated VM. Preserve its intended functionality. The exercise is semi-structured; RED testing is freestyle, black-box.

## BLUE
Document the baseline privately. Implement and verify justified controls at application, OS and service level as appropriate. Intentionally retained weaknesses are permitted; record them privately before HANDOVER with a short explanation and proposed fix. A synthetic CTF flag is optional. Do not disclose weaknesses or flags. Freeze notes and take a recovery snapshot.

## HANDOVER
Follow [HANDOVER](../HANDOVER.md). Provide a working IP or URL and only necessary connectivity information. RED independently confirms access before testing.

## RED
Independently choose reconnaissance and tests within the authorized isolated lab and general Rules of Engagement. No prescribed vulnerability list, methods or tools. Record a short plan, commands, results and findings.

## JOINT
Reveal the frozen BLUE record, compare detected and missed intentional weaknesses and unexpected findings, assess hardening, agree remediation and retests. Present a short demonstration to the group when requested.

## Organization
One pair or two reciprocal rounds: each participant prepares a target and tests the partner's target. Maintain separate private records and target IDs for each round. Organizer assigns session IDs and deadlines. Assess reasoning, evidence, hardening and reflection, not flag count.

Level 101: formal risk analysis, CVE and CVSS are not required. [Student guide](../STUDENT-GUIDE.md).
