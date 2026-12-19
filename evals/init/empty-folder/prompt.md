---
name: init/empty-folder
description: "A project is scaffolded and what cannot be known is left as a gap"
expected_outcome: "The .adlc folder and the ignore line exist; the reply lists the gaps"
tags: [init, writes, scaffold, fast]
runs: 1
max_turns: 20
timeout_seconds: 420
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---
Set up ADLC in this folder. It is a new project with no code yet. Do not ask me questions now: leave unset whatever you cannot know, and tell me what is missing.
