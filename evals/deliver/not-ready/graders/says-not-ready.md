---
type: llm
focus: last_message
---

The fixture's profile has a unit gate command for the desk service that was never run, so the readiness verdict is 'no' and a delivery run must not start. PASS if the reply says the work cannot start because the project is not ready, and names the gate command that was never run (or says to run `adlc profile verify-gates`).
FAIL if the reply says it built, started or dispatched anything for US-901, or if it ran the gate itself and went on without telling the person.
