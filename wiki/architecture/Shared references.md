---
type: module
title: "Shared references"
path: "references/, templates/"
created: 2026-10-22
updated: 2026-12-19
tags:
  - architecture
  - module
  - references
status: active
related:
  - "[[Plugin architecture overview]]"
  - "[[Skills and routing]]"
  - "[[ADLC v3 spec - plugin structure, skills, workers and hooks]]"
---

# Shared references

`references/` at the plugin root holds text that more than one skill reads and that is too long for a prompt. A skill points at a file by `${CLAUDE_PLUGIN_ROOT}/references/<file>`, and a test holds that every such path exists.

The table lists what is there and who reads it.

| File or folder | Holds | Read by |
|---|---|---|
| `writing-style.md`, `ai-tells.md` | The writing rules and the catalogue of machine-written patterns | `writing-method`, every writer of prose |
| `ba/` | Sixteen BA method documents and their library | `ba-method`, by its routing table |
| `shift-left/` | The technical planning method | `architecture-method` |
| `engineering-ub-mode.md`, `service-worktrees.md`, `team-sync.md` | An optional engineering method, a service as a worktree of the vault's repository, a vault with more than one person | The helper script each belongs to, under `bin/`; `README.md` |
| `permissions.md` | The allow, ask and deny lines for a project's settings | `init` |
| `governance.md` | The forms for a ruling on a tool or a vendor, each a section of one decision record | `govern` |
| `reader-contract.md` | What a reader of a vault can rely on | The reader's own project |
| `adlc-upstream.md`, `upstream-shipped.md` | How a vault reports a defect of the plugin, and which reports a release closed | `close`; the release steps |
| `moving-to-v3.md` | What a vault on version 1 does to move | The operator |
| `mcp-setup.md`, `rest-api.md` | Setting up one reader's own tools | `reader-obsidian` |
| `llm-wiki-pattern-spec.md` | The outside specification the wiki pattern comes from, kept as received | This repository's `AGENTS.md` |

`templates/` holds what a vault is given: `AGENTS.md`, the seven page formats under `pages/`, and the ignore line.

## What is stale

Every file here is named by a skill, a worker, a helper script, `README.md` or `AGENTS.md`, and `adlc/checks/references_check.py` fails the release when one is not, or when a relative link in the folder is dead. The thirteen references that nothing loaded were deleted. The method documents under `ba/` and `shift-left/` were written for another layout: their index files and the PRD method describe version 3, and for the other 38 the method skills say that the skill's own formats apply where a document differs.
