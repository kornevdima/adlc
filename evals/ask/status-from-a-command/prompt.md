---
name: ask/status-from-a-command
description: "A status is read from a command run now, not from memory"
expected_outcome: "The answer names US-901 as in progress and US-902 as planned, from adlc output"
tags: [ask, read-only, scaffold, fast]
runs: 1
max_turns: 20
timeout_seconds: 420
allowed_tools: [Read, Glob, Grep, Skill, Bash]
---
Which stories are in progress right now, and which are still planned?
