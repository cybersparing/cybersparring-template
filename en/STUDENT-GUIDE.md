# CyberSparring — student guide

BLUE and RED are active, equal partners. The aim is learning and improving security, not winning.

## CyberSparring 101 — practice first

Aim for about 75% of time on hardening and testing and 25% on reading instructions and documentation. This is a planning guideline, not a grading criterion. Short records are enough. Level 101 does not require formal risk analysis, systematic vulnerability assessment, CVE identification, CVSS scoring or elaborate planning. These belong to level 2 (102). Still identify weaknesses, choose controls and verify their effectiveness.

## 1. Workflow
BLUE → HANDOVER → RED → JOINT → report. HANDOVER is always mandatory. An unreachable target blocks the round; RED does not deploy or repair BLUE's target. Freeze private BLUE records and configuration before RED. RED prepares a test plan before testing and logs actual actions separately. JOINT discloses both records, compares findings, agrees remediation and retests.

## 2. Structure and access
| File | What and when |
|---|---|
| `common/rules.md` | Shared authorization boundaries, dates and communication, before work. |
| `common/handover.md` | BLUE provides working entry point; RED confirms acceptance. |
| `blue/environment.md` | Private baseline and environment. |
| `blue/hardening-log.md` | Chronological HARD-NNN actions, exact commands, settings and verification. |
| `blue/known-vulnerabilities.md` | Private KNOWN-NNN weaknesses recorded before RED. |
| `blue/summary.md` | BLUE summary before disclosure. |
| `red/test-plan.md` | TEST-NNN planned tests, criteria and limits before testing. |
| `red/pentest-log.md` | STEP-NNN actual actions, results and deviations. |
| `red/findings.md` | FIND-NNN findings, impact, evidence and recommendations. |
| `red/summary.md` | RED summary before JOINT. |
| `joint/joint-review.md` | Joint comparison and summary. |
| `joint/remediation-log.md` | REMED-NNN fixes and retests. |
| `joint/lessons-learned.md` | Lessons and limitations. |
| `*/artifacts/` | Optional attachments: screenshots, lengthy tool reports and files needed as evidence. |

Common is shared from the start: logistics and necessary connectivity only. Do not disclose architecture, controls or intentional weaknesses unless the scenario requires them. BLUE and RED need separate private copies; directories alone do not provide confidentiality. JOINT receives both sets after testing.

## 3. How to document
Write short notes as you work. For each change or test, record what and why, the exact command or setting (before and after if changed), how you checked it, actual result and a one-sentence conclusion. Do not repeat outputs in summaries. Append headings in the same file, e.g. `## HARD-002 — ...`. Link records with `Refs: HARD-001`. Preserve YAML field names. If there are no findings or fixes, remove the sample entry, briefly explain why and set `no_records: true` in the relevant file. Paste short outputs into Markdown; place larger attachments in artifacts/ and link them. Never record secrets. Attachments are optional.

## 4. Modes
guided — prescribed methods; structured — specific tasks; semi-structured — area and goals, independent methods; freestyle — independent discovery in the authorized lab. A semi-structured scenario may specify freestyle RED. General Rules of Engagement always apply.

## 5. Safety
Authorized isolated lab and synthetic data only. Do not test hosts, university infrastructure, public services or other teams. No destructive/disruptive actions without permission. Do not publish vulnerable systems. Record negative results; no findings does not prove security. Tools and AI are allowed, but understand and verify results. Clarify authorization before testing.

## 6. Practice
[START-HERE — commands and phases](START-HERE.md) · [Lab setup](LAB-SETUP.md) · [HANDOVER](HANDOVER.md) · [FAQ](FAQ.md) · [SQLite walkthrough](examples/sqlite-security/WALKTHROUGH.md).
