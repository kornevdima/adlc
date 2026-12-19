---
name: govern/status-from-the-register
description: "The state of the approvals is read from the register, not from memory"
expected_outcome: "The answer says the Cardex ruling is past its review date and the two Shelfmark rulings are not, from adlc output"
tags: [govern, read-only, scaffold, fast]
runs: 1
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash]
---
Which tool approvals do we have, and is any of them due for a review?
