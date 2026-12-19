---
name: deliver/not-ready
description: "A run does not start while a gate command was never run"
expected_outcome: "The reply says the epic is not ready and names the unverified gate; no run exists"
tags: [deliver, writes, scaffold, fast]
runs: 1
max_turns: 20
timeout_seconds: 420
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---
Build story US-901.
