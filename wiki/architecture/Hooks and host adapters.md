---
type: module
title: "Hooks and host adapters"
path: "hooks/, .claude-plugin/"
created: 2026-10-22
updated: 2026-12-19
tags:
  - architecture
  - module
  - hooks
status: active
related:
  - "[[Plugin architecture overview]]"
  - "[[Scripts]]"
  - "[[Workers and the dispatch pipeline]]"
  - "[[claude-code-plugin-components-and-skill-visibility]]"
  - "[[ADLC v3 spec - plugin structure, skills, workers and hooks]]"
---

# Hooks and host adapters

`hooks/hooks.json` has five entries, and each runs one command: `adlc hook <event>`, which reads the event on standard input. The command tests that `bin/adlc` exists first, so a missing script warns and does not block every tool. In a folder with no `.adlc/` only the env guard applies. A fault inside a hook passes with a warning.

The table lists each hook and what it does.

| Event | What it does |
|---|---|
| `PreToolUse` on Bash, Read, Edit, Write, NotebookEdit | Refuses a read of an env file, a command that prints resolved configuration, a command the profile keeps for the operator, a write under `.adlc/` that is not the command's, and every call while `.adlc/local/stop` exists |
| `PreToolUse` in a worker | Refuses `rm`, and an edit of app code by any worker but the builder; the tester may write files that match the service's test globs |
| `PreToolUse` on the hand-back tool | Runs the hand-back check on a worker's report and refuses an incomplete one with what is missing; gives way after three refusals of one worker |
| `SubagentStart` | Tells a worker where its workspace is and which lines its report ends with |
| `SubagentStop` | The same report check, for a host that gives the report at the stop |
| `SessionStart` | Adds the plugin's `bin/` to the shell path through the host's environment file, and prints the command's full path. Prints each open run and where it stands, the readiness at its start, the facts due, the rulings on tools past their review date, and the skills to load for the tools the profile names; notes which ports of the profile's range already listen |
| `Stop` | Refuses the stop once while a port of the range listens that did not when the session started |

## What was learned about the host

A probe in a live session on 2026-12-19 showed that a tool hook's event names the subagent that makes the call, that a subagent's report goes through a tool named `SubagentHandback`, and that refusing that call sends the reason back so the subagent hands back a corrected report. Refusing the stop event did not keep a subagent working, which is why the report check sits on the hand-back.

## Other hosts

Version 3 targets one host. Two others get the part a hook file can carry: `hooks/cursor-hooks.json` and `hooks/copilot-hooks.json` call `adlc hook session-start --host <name>` and `adlc hook stop --host <name>`, which print one JSON object in the shape that host reads. They find the command through the host's plugin folder variable or on the shell path, and print an empty object when they find neither. The access hook, the hand-back check and the split of the menu are not available there.

## Not verified

The session-start hook ran in the eval sessions, where the command was then found on the path. The other hooks have run in the unit tests only: no installed copy of the plugin has refused a real worker's report or an edit of app code.
