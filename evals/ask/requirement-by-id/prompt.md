---
name: ask/requirement-by-id
description: "A requirement is answered from its capability page, with its source"
expected_outcome: "The answer states FR-202 and names its capability page; nothing is written"
tags: [ask, read-only, scaffold, fast]
runs: 1
max_turns: 20
timeout_seconds: 420
allowed_tools: [Read, Glob, Grep, Skill, Bash]
---
What does FR-202 require, and since when has it been in place?
