---
type: source
title: "Claude Code documentation: plugin components, skill visibility, subagent fields and hooks"
source_type: official-documentation
author: "Anthropic"
date_published: 2026-12-19
url: "https://code.claude.com/docs/en/plugins/components.md"
confidence: high
status: reviewed
created: 2026-12-19
updated: 2026-12-19
tags: [source, claude-code, plugins, skills, subagents, hooks]
key_claims:
  - "A skill with `user-invocable: false` is hidden from the slash menu and can still be invoked by the model; `disable-model-invocation: true` does the reverse."
  - "A plugin subagent honours `skills` (preloaded skill content), `tools`, `disallowedTools`, `model`, `effort` and a few more; `permissionMode`, `hooks`, `mcpServers` and `initialPrompt` are ignored for plugin subagents."
  - "No field hides a subagent from users or restricts it to dispatch by a skill; a deny rule on `Agent(<name>)` in settings is the documented control."
  - "On `PreToolUse` an exit code of 2 blocks the tool call; on `Stop` and `SubagentStop` it prevents the agent from stopping."
  - "`CLAUDE_PLUGIN_ROOT` changes on each update; `CLAUDE_PLUGIN_DATA` is a per-user directory that survives updates. No per-project folder owned by a plugin is documented."
  - "Commands are called the older format; new prompts are written as skills, rules that must always hold go in hooks, and delegated work in agents."
---

# Claude Code documentation: plugin components, skill visibility, subagent fields and hooks

Facts from the Claude Code documentation, read on 2026-12-19 in two passes. A helper agent read the live pages and could not fetch the two longest in full. The gaps were then closed from a mirror of the documentation kept on GitHub (`ericbuess/claude-code-docs`, updated the day before), where the hooks, skills and subagents pages were read directly. The points below marked as read in the mirror are first-hand.

## Skills

- `user-invocable: false` (the default is true): the skill is hidden from the slash menu and cannot be run by name by a person. The model can still invoke it, and its description stays in context.
- `disable-model-invocation: true` (the default is false): the model cannot invoke the skill by itself; a person can still run it. It also blocks preloading the skill into a subagent.
- A skill is a folder with `SKILL.md` and supporting files that are referenced from it; scripts are executed, not loaded. The page advises keeping `SKILL.md` under 500 lines.
- There is no private or nested skill type. The documented way to keep a technical skill out of the menu is the visibility field. The page's own example for `user-invocable: false` is background knowledge that is not a command (read in the mirror).
- `context: fork` runs a skill in a forked subagent context, `agent` names the subagent type for it, and `background: false` makes the caller wait for its result. A skill can also carry `allowed-tools`, `disallowed-tools`, `model`, `effort` and its own `hooks` (read in the mirror).

## Subagents in a plugin

- Fields honoured for plugin subagents include `name`, `description`, `model`, `effort`, `maxTurns`, `tools`, `disallowedTools`, `skills`, `memory`, `background`, `isolation` and `color`.
- `skills` preloads skill content into the subagent: the full content, not only the description. The subagent can still invoke unlisted skills through the Skill tool (read in the mirror).
- `permissionMode`, `hooks`, `mcpServers` and `initialPrompt` are ignored for plugin subagents. A plugin ships hooks in `hooks/hooks.json`.
- Nothing hides a subagent or limits who may dispatch it. A deny rule on `Agent(<name>)` in settings blocks starting it.

## Hooks

- Events include `SessionStart`, `SessionEnd`, `UserPromptSubmit`, `Stop`, `PreToolUse`, `PostToolUse`, `SubagentStart`, `SubagentStop`, `TaskCreated`, `TaskCompleted`, `PreCompact` and `PostCompact`, among others.
- Exit code 2 blocks on `PreToolUse` (the tool call) and on `UserPromptSubmit` (the prompt), and prevents stopping on `Stop` and `SubagentStop`. On `PostToolUse` it only shows the message, since the tool already ran.
- A hook is an ordinary script that receives the event as JSON on standard input. Reading a project file to decide is not described as a feature; it follows from the hook being a script.
- Plugin hooks register when the session loads the plugin.
- **Keeping a subagent working.** A `SubagentStop` hook receives the agent type and its last message, and can return `decision: "block"` with a reason; the subagent receives that text and continues. A subagent that hands back through the hand-back tool delivers its report as that call's input, which a `PreToolUse` hook on the tool can read (read in the mirror).
- **Completion criteria.** `TaskCompleted` runs when a task is being marked complete, and the page names its use: enforcing criteria such as passing tests before a task can close (read in the mirror).
- **Five hook types:** `command`, `http`, `mcp_tool`, `prompt` (a model judges allow or block) and `agent` (a verifier with tool access). `PreToolUse`, `PostToolUse`, `Stop`, `SubagentStop`, `TaskCompleted` and `UserPromptSubmit` support all five (read in the mirror).
- **A missing script does not block.** On `Stop`, `SubagentStop` and `TaskCompleted`, an exit code of 2 with a "no such file" message is treated as a missing script and does not block (read in the mirror).

## Paths and data

- `CLAUDE_PLUGIN_ROOT` is the install directory and changes on each update, so state must not be written there.
- `CLAUDE_PLUGIN_DATA` is a per-user directory that survives updates, for dependencies and caches.
- `CLAUDE_PROJECT_DIR` is the project directory.
- A per-project folder owned by a plugin is not documented.

## What a plugin may ship

Skills, agents, hooks, MCP servers, a `bin/` folder added to the shell path, monitors, output styles and themes. Commands are the older format; skills supersede them for new work. The stated split: prompts as skills, rules that must always hold as hooks, delegated work as agents.

> [!gap] Whether one skill can load another that is marked not user-invocable is not stated on the pages read. The mirror is a third party's copy; it matched the live pages wherever both were read.

## Related

- [[claude-code-settings-files-and-precedence]]
- [[cca-professional-practitioner-guide]]
- [[Proposed architecture for project scaffolding and rule enforcement]]
