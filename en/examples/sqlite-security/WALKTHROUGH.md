# Walkthrough

Shared code: `examples/sqlite-security/lab` at the repository root. Python 3, no extra dependencies. Open two terminals on one computer. Phases are demonstration profiles, not an automatic production SQLite hardening tool.

## 1. BLUE — baseline
In lab run `python app.py --phase baseline`. From another terminal/browser open `http://127.0.0.1:8765/health`, then `/metadata` and `/diagnostics` on that address. Record HTTP status and disclosed information. Stop with Ctrl+C.
## 2. BLUE — hardening
Run `python app.py --phase blue`. Compare profiles in app.py: queries have been parameterized from the outset; metadata is disabled. Diagnostics is deliberately retained. Complete HARD-001 and private KNOWN-001. Check `/items?name=Training%20notebook`.
## 3. HANDOVER
Share only the health URL and readiness. A second terminal or partner on the same host independently opens it. If unreachable, mark BLOCKED; do not start RED.
## 4. RED
Verify availability and functionality, then the two demonstration endpoints metadata and diagnostics. Record observations, interpretations, evidence and limitations. These checks are disclosed for this tutorial; in real freestyle they are not prescribed. Do not test other services.
## 5. JOINT
Compare records. Stop the server and run `python app.py --phase joint`. Repeat checks. Complete REMED-001, joint review and lessons learned. Run `python -m unittest -v test_security` in lab to reproduce the expected results.
## 6. Report
From the repository root run `python scripts/prepare_workspace.py --lang en --output ../sqlite-example`. Copy the contents of reference/ into that workspace, overwriting documentation. Install requirements.txt and run `python scripts/validate.py --submit` from the workspace. Compare the PDF with JOINT records. Do not submit the example as your own work.
