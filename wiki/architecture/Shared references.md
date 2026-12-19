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
| `concerns/` | Design, operations, QA, security and writing concerns | The method skills |
| `permissions.md` | The allow, ask and deny lines for a project's settings | `init` |
| `governance.md` | The forms for a ruling on a tool or a vendor | `govern` |
| `reader-contract.md` | What a reader of a vault can rely on | The reader's own project |
| `adlc-upstream.md`, `upstream-shipped.md` | How a vault reports a defect of the plugin, and which reports a release closed | `close`; the release steps |
| `moving-to-v3.md` | What a vault on version 1 does to move | The operator |
| `review-policy.md`, `git-flow.md`, `git-setup.md`, `service-worktrees.md`, `team-sync.md`, `engineering-ub-mode.md`, `operator-profile.md`, `technical-planning.md`, `routes.md`, `research-program.md`, `mcp-setup.md`, `rest-api.md`, `ba-suite-pipeline.md`, `llm-wiki-pattern-spec.md` | Conventions and background from version 1 | Linked from a skill only where a test finds the link |

`templates/` holds what a vault is given: `AGENTS.md`, the seven page formats under `pages/`, and the ignore line.

## What is stale

Most of the documents in the last row, and the sixteen under `ba/`, were written for version 1. They name skills, folders and workers that are gone. Their file paths were corrected when they moved; their prose was not. The method skills say their own formats apply where a document differs.
