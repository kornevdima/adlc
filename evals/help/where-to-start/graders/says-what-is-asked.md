---
type: llm
focus: last_message
---

PASS if the reply routes the person to the `discover` skill (after `init` if the project is not set up) and says that they will be asked to approve the capability list before requirements are written, or to accept the backlog.
FAIL if it routes them to `deliver`, or starts doing the work itself.
