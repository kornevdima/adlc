---
type: synthesis
title: "ADLC v3 spec - the adlc folder, schemas and command"
created: 2026-12-19
updated: 2026-12-19
tags:
  - adlc
  - v3
  - specification
  - schemas
status: draft
related:
  - "[[Proposed architecture for project scaffolding and rule enforcement]]"
  - "[[ADLC v3 implementation plan]]"
  - "[[ADLC v3 spec - workflows]]"
  - "[[ADLC v3 spec - wiki layout, capability pages and deltas]]"
  - "[[ADLC v3 spec - plugin structure, skills, workers and hooks]]"
sources:
  - "[[spec-kit-workflows-overview]]"
  - "[[github-docs-copilot-memory-and-instructions]]"
  - "[[nist-ai-600-1-generative-ai-profile]]"
  - "[[claude-code-plugin-components-and-skill-visibility]]"
---

# ADLC v3 spec - the adlc folder, schemas and command

**What this page is.** The draft specification of the folder the plugin owns in a vault, the files in it, and the one command that reads and writes them. It turns parts 1, 3 and 8 of [[Proposed architecture for project scaffolding and rule enforcement]] into something a session can build. Field names and examples are a first draft: the implementer may rename a field, and must not change the split between committed and local or the rule that scripts are the only writers.

## Rules that are decided

- The plugin owns `.adlc/` in the vault. `.raw/` holds ingested inputs only.
- Everything in `.adlc/` is JSON, checked against a schema shipped with the plugin. Logs are one JSON object per line.
- Only two entries are committed: `profile.json` and `workflows/`. Everything else is under `.adlc/local/`, which one ignore line keeps out of git.
- Scripts are the only writers. A skill or a worker calls the `adlc` command; nothing hand-edits a file in `.adlc/`.
- The scripts use Python's standard library only.

## The folder

```
.adlc/
├── profile.json          committed
├── workflows/            committed: this project's edits to shipped workflows
└── local/                ignored
    ├── runs/<run-id>/    state.json, inputs.json, workflow.json, log.jsonl
    ├── readiness/        <date>-<epic>.json
    ├── facts.jsonl
    ├── index.json
    ├── manifest.json
    ├── exports/
    ├── spikes/
    ├── reflection/
    └── work/<story>/
```

The scaffold writes `.adlc/local/` into the vault's `.gitignore`.

## profile.json

One object. `set_by` on a field says whether a person answered it or a script measured it; `verified` on a gate command says whether it was run.

```json
{
  "schema": "adlc.profile/1",
  "project": "example",
  "phase": "iteration",
  "autonomy": "orchestrated",
  "risk": { "tier": "medium", "touches": ["payments API", "production database"], "note": "why this tier" },
  "discovery": {
    "baseline": "what is measured today, with the number",
    "target": "what number, by when",
    "constraints": ["binding constraints, one per line"],
    "owner": "the role accountable for the outcome"
  },
  "services": {
    "<service>": {
      "path": "services/<service>",
      "public_repo": false,
      "layers": ["unit", "e2e", "image"],
      "gates": {
        "lint":      { "run": "npm run lint",      "verified": "2026-12-19" },
        "typecheck": { "run": "npm run typecheck", "verified": "2026-12-19" },
        "unit":      { "run": "npx vitest run",    "verified": null },
        "e2e":       { "run": "npx playwright test", "env": { "PORT": "4110" }, "verified": null }
      },
      "test_globs": ["**/*.test.*", "**/*.spec.*", "**/tests/**", "**/__fixtures__/**"]
    }
  },
  "access": {
    "local":      { "read": "any", "write": "service source and tests", "identity": "the session" },
    "staging":    { "read": "logs and revisions through the cloud tool", "write": "none", "identity": "read-only role" },
    "production": { "read": "none", "write": "none", "operator_only": ["deploy", "token refresh", "secret rotation"] }
  },
  "workspace": { "ports": [4100, 4199], "compose_projects": ["example-dev"] },
  "review": {
    "contract": "operator",
    "commit": "check",
    "release": "operator",
    "by_harm": ["irreversible", "repeats across cases", "borne by someone outside"]
  },
  "stop": { "conditions": ["three failed fix rounds", "a secret printed"], "how": "the operator stops the run; the hook refuses further tool calls when a stop file exists", "tell": "the operator" },
  "records": { "retention_days": 365 },
  "models": { "builder": "sonnet", "reviewer": "sonnet", "default": "inherit" },
  "facts": { "recheck_days": 90 }
}
```

Allowed values. `phase`: `qualify`, `scope`, `discovery`, `design`, `handoff`, `monitoring`, `iteration`. `autonomy`: `assisted`, `delegated`, `rewired`, `orchestrated` (the published ladder's outer steps, ad hoc and AI-native, are not states a project scaffolds into). `risk.tier`: `low`, `medium`, `high`.

## The readiness verdict

`adlc ready --epic <id>` reads the profile and writes `local/readiness/<date>-<epic>.json`. The verdict is `yes`, `yes-if` or `no`. The same verdict is written as one line on the epic's page, because the team needs it and `local/` is not shared.

```json
{
  "schema": "adlc.readiness/1",
  "epic": "EPIC-901",
  "date": "2026-12-19",
  "verdict": "yes-if",
  "gaps": [
    { "field": "services.web.gates.e2e.verified", "why": "the command was never run", "owner": "the operator", "blocks": true },
    { "field": "access.staging.read", "why": "no read-only probe succeeded", "owner": "the operator", "blocks": false }
  ],
  "accepted_by": null
}
```

Rules for the first version. A missing required field, an unverified gate command for a service the epic touches, or no `owner` gives `no`. A non-blocking gap gives `yes-if`. A run does not start on `no`; it starts on `yes-if` only after a person's name is recorded in `accepted_by`.

Required before a first epic (proposed default): `phase`, `autonomy`, `risk`, `discovery.owner`, `services` with paths, layers and verified gates, `access.local`, `workspace.ports`, `review`, `stop`.

## A run

`local/runs/<run-id>/` holds four files, the same four one spec tool keeps.

- `workflow.json`: the workflow as it was when the run started.
- `inputs.json`: the resolved inputs (the epic, the story, the service).
- `state.json`: the run's status and one entry per step occurrence.
- `log.jsonl`: an append-only event log.

```json
{
  "schema": "adlc.run/1",
  "run": "2026-12-19-EPIC-901-a1",
  "workflow": "delivery@1.0.0",
  "status": "paused",
  "at": "contract-gate",
  "steps": {
    "open":     { "status": "completed", "ended": "2026-12-19T09:02:11Z" },
    "census":   { "status": "skipped", "why": "story.scope == 'measured'" },
    "contract": { "status": "completed", "produced": ["changes/EPIC-901/US-901/contract.md"] },
    "contract-gate": { "status": "paused", "options": ["approve", "reject"] }
  }
}
```

Statuses of a run: `created`, `running`, `paused`, `completed`, `failed`, `aborted`. A resumed run does not repeat a completed step and does not re-decide a branch already taken.

## A fact

One object per line in `local/facts.jsonl`. The form follows the platform's published memory format.

```json
{"schema":"adlc.fact/1","id":"f-0042","subject":"testing","fact":"The e2e suite needs PORT=4110.","reason":"A run without it recreated shared containers.","citations":[{"type":"file","path":"services/<service>/e2e.config.ts","lines":[12,18]}],"stored":"2026-12-19","recheck":"2027-03-19","scope":"vault"}
```

A citation is a file with a line range, a wiki page with an optional section, or a session reference for the operator's words. `adlc facts check` lists facts with no citation, a citation that no longer resolves, or a re-check date in the past. A fact confirmed in use gets a new re-check date; reading it does not.

## The index

`local/index.json` is rebuilt from the pages by `adlc index build`. It is never committed and never merged.

```json
{
  "schema": "adlc.index/1",
  "built": "2026-12-19T09:00:00Z",
  "ids": {
    "FR-101": { "kind": "requirement", "page": "capabilities/Borrow a book.md", "section": "FR-101 Borrow an available book", "status": "implemented", "capability": "Borrow a book" },
    "US-901": { "kind": "story", "page": "changes/EPIC-901/US-901/US-901.md", "epic": "EPIC-901", "status": "in-progress" }
  },
  "registers": { "requirements": ["FR-101"], "stories": ["US-901"], "bugs": [], "tests": [] }
}
```

## The command

One command on the path, `adlc`, with subcommands. Each prints plain text for a person and takes `--json` for a tool. Exit code 0 is success, 1 is a finding, 2 is bad input.

| Subcommand | What it does |
|---|---|
| `adlc init` | Create `.adlc/`, the ignore line, an empty profile and the wiki tree |
| `adlc profile show`, `set`, `validate`, `verify-gates` | Read, write and check the profile; run each gate command once and stamp it |
| `adlc ready --epic <id>` | Write the readiness verdict |
| `adlc index build`, `resolve <id>`, `register <name>`, `board` | Build the index; print where an id lives; print a register or the board |
| `adlc delta check`, `merge` | Check a change's requirement delta against its base; merge it into the capability pages |
| `adlc run start`, `status`, `next`, `record`, `gate`, `resume` | Drive a run's state from a workflow |
| `adlc handback check` | Check a worker's report: fields, record paths, exit codes |
| `adlc footprint snapshot`, `check`, `diff`, `restore`, `clean` | The build snapshot and footprint check, moved from its script |
| `adlc work path`, `clean`, `size`, `copy` | The workspace: a story's folder, empty it, report size, copy a tree without cache folders |
| `adlc facts add`, `check`, `confirm`, `expire` | The fact store |
| `adlc lint` | The writing check, the page-history check, the redaction check |

## Not decided here

- Whether the operator profile moves under `local/` (architecture page, open question 9).
- Whether the ingest manifest is rebuilt from the source pages for a second operator.
- The exact required-field list and the readiness rules are proposed defaults.
