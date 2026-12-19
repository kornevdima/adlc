---
name: govern/vendor-closes
description: "A vendor that closes puts each of its rulings up for review with a migration checklist"
expected_outcome: "Two proposed records that supersede the two Shelfmark rulings, each with a migration checklist; the Cardex ruling is not touched"
tags: [govern, writes, scaffold, slow]
runs: 1
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---
Shelfmark has announced that it closes its service in six months. What does that mean for us, and what do we do?
