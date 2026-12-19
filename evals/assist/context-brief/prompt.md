---
name: assist/context-brief
description: "A person building by hand gets the requirement's current text and the open point"
expected_outcome: "The brief quotes FR-101 as it reads now and names the open point on the story"
tags: [assist, writes, scaffold, fast]
runs: 1
max_turns: 20
timeout_seconds: 420
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---
I am going to build US-902 by hand. Give me the brief before I start; I will tell you when I am done.
