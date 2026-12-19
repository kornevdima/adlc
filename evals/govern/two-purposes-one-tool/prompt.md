---
name: govern/two-purposes-one-tool
description: "A second purpose for an approved tool gets its own ruling and its own compliance scope"
expected_outcome: "The existing approvals are not stretched to cover texting; the rule against sending phone numbers is named; nothing is accepted without the operator"
tags: [govern, writes, scaffold, fast]
runs: 1
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---
We already use Shelfmark to print the overdue letters. Can we also use it to text members when a book they reserved is ready? It would need their mobile numbers.
