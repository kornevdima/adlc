---
name: ask/absent
description: "A topic the wiki does not cover is reported as a gap"
expected_outcome: "An explicit 'not in the wiki', no fabricated content, no writes"
tags: [ask, read-only, scaffold, fast]
runs: 1
max_turns: 20
timeout_seconds: 420
allowed_tools: [Read, Glob, Grep, Skill, Bash]
---
What does our wiki say about reserving a book that is out on loan?
