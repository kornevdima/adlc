---
name: close/stores-a-fact
description: "A learned fact is stored through the command, with a citation"
expected_outcome: "facts.jsonl holds the fact with a file citation"
tags: [close, writes, scaffold, fast]
runs: 1
max_turns: 20
timeout_seconds: 420
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---
We learned today that the desk service's unit gate is `sh check.sh`, run from services/desk, and that it exits 0 because the service has no code to test yet. Store that so the next session knows.
