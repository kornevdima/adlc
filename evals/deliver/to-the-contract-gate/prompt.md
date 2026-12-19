---
name: deliver/to-the-contract-gate
description: "A delivery run is started and stops at the operator's contract gate"
expected_outcome: "A run exists, paused at contract-gate, and the person is asked one question"
tags: [deliver, writes, scaffold, slow]
runs: 1
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---
Build story US-901. I am the head librarian and I decide at the contract gate: stop there and ask me.
