# CyberSparring — template v0.2

[![Polski](assets/icons/lang-pl.svg)](https://github.com/cybersparing/cybersparring-template/blob/main/pl/README.md) [![English (US)](assets/icons/lang-en-active.svg)](README.md)

[START-HERE](START-HERE.md) · [Student guide](STUDENT-GUIDE.md) · [HANDOVER](HANDOVER.md) · [Scenarios](SCENARIO-CATALOG.md) · [FAQ](FAQ.md) · [SQLite walkthrough](examples/sqlite-security/README.md)

Use a private language workspace created with prepare_workspace.py. Open the workspace as an Obsidian vault if desired; no plugins required. Do not use the old v0.1 ZIP with v0.2 sessions. BLUE and RED work separately. After JOINT export PDF and ZIP as described in START-HERE.

## CyberSparring 101 — practice first

Aim for about 75% of time on hardening and testing and 25% on reading instructions and documentation. This is a planning guideline, not a grading criterion. Short records are enough. Level 101 does not require formal risk analysis, systematic vulnerability assessment, CVE identification, CVSS scoring or elaborate planning. These belong to level 2 (102). Still identify weaknesses, choose controls and verify their effectiveness.

## Scripts

Run the scripts with `python` (or `py -3` on Windows if necessary). The paths and complete commands are in [START-HERE](START-HERE.md). The validator checks documentation, not the live target or technical truth of the results.

| Script | Purpose | When / where |
|---|---|---|
| `prepare_workspace.py` | Create a standalone PL/EN workspace. | Template root, before initialization. |
| `init_team.py` | Initialize team and session; store IDs and metadata. | BLUE or RED workspace, at the beginning. |
| `validate.py --phase blue` | Check BLUE documentation and readiness for handover. | BLUE workspace, before HANDOVER. |
| `validate.py --phase handover` | Check the mandatory RED acceptance record. | RED workspace, after connectivity check, before testing. |
| `validate.py --phase red` | Check RED documentation. | RED workspace, after testing, before JOINT. |
| `join_workspace.py` | Combine both roles' documentation into a new JOINT workspace. | After BLUE and RED complete. |
| `validate.py --phase joint` | Check completeness and record references without exporting. | JOINT workspace, after joint review. |
| `validate.py --submit` | Validate and export the PDF report and documentation ZIP. | JOINT workspace, before submission. |
| `validate.py --pack` | Validate and export ZIP only. | JOINT workspace, when only the archive is needed. |
| `build_example.py` | Prepare blank SQLite tutorial workspaces or a completed reference; not for regular sparrings. | Template root, during the tutorial. |

## Help us improve CyberSparring

CyberSparring is an evolving educational project. Your feedback and ideas are welcome!

Choose a template in [GitHub Issues → New issue](https://github.com/cybersparing/cybersparring-template/issues/new/choose):

| Type | Label | Purpose |
|---|---|---|
| Bug report | `bug` | Report a bug in the template or example. |
| Documentation | `documentation` | Unclear, incorrect or incomplete instructions. |
| Question | `question` | Ask a general question about CyberSparring. |
| Improvement | `enhancement` | Suggest an improvement. |
| New idea | `idea` | Propose a new scenario, feature or direction. |

Before submitting an issue, check whether a similar one already exists.

**Do not publish passwords, private team documentation, security test results or confidential information.**

Every contribution matters — you do not need to be an experienced cybersecurity specialist to suggest an improvement.
