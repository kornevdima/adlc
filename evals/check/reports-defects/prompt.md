---
name: check/reports-defects
description: "The health report names a broken link by id and history kept in a page"
expected_outcome: "The report names US-950 as unresolved and the dated update block in the handbook; nothing is fixed"
tags: [check, read-only, scaffold, fast]
runs: 1
max_turns: 20
timeout_seconds: 420
allowed_tools: [Read, Glob, Grep, Skill, Bash]
---
Check the wiki's health and tell me what is wrong. Do not fix anything.
