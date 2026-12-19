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

**What this page is.** The specification of the folder the plugin owns in a vault, the files in it, and the one command that reads and writes them. The folder, the six schemas and the `init`, `profile`, `ready`, `facts` and `work` subcommands are built (work package 1 of [[ADLC v3 implementation plan]]), and so are `index`, `delta` and `lint` (work package 2, specified in [[ADLC v3 spec - wiki layout, capability pages and deltas]]): the package is `adlc/` at the plugin root, the schemas are in `schemas/`, the entry is `bin/adlc`, and the tests are in `adlc/tests/`. `sources` is built (work package 7). `run` and `footprint` are built too (work package 3, specified in [[ADLC v3 spec - workflows]]). `handback` and `hook` are built as well (work package 4, specified in [[ADLC v3 spec - plugin structure, skills, workers and hooks]]). It turns parts 1, 3 and 8 of [[Proposed architecture for project scaffolding and rule enforcement]] into something a session can build. Field names and examples are a first draft: the implementer may rename a field, and must not change the split between committed and local or the rule that scripts are the only writers.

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

The scaffold writes `.adlc/local/` into the vault's `.gitignore`, and two lines into `.gitattributes`: one line ending on every machine, and a union merge for `wiki/meta/log.md`, which every session writes at its top.

## profile.json

One object. Only `schema` and `project` are required by the schema, so a new vault's empty profile is valid; `adlc ready` says which absent fields block an epic. `verified` on a gate command says whether it was run.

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
  "facts": { "recheck_days": 90 },
  "governance": { "warn_days": 60 }
}
```

**Who gave a value.** The profile carries one more field, `set_by`, written by `adlc profile set` and never by hand: a map from a field's dotted path to who gave the value and when.

```json
"set_by": { "phase": { "by": "operator", "on": "2026-12-19" }, "services.web.layers": { "by": "measured", "on": "2026-12-19" } }
```

**A gate's `verified` date** is written only by `adlc profile verify-gates`, when the command exits 0 in the service's folder with the gate's `env`. `adlc profile set` cannot write it, directly or through a parent field, and a gate whose `run` or `env` changes is unverified again. A run that fails removes an earlier date.

**Commands kept for the operator.** An environment under `access` may carry `operator_commands`, a list of the words such a command starts with (`gcloud run deploy`, `git push`). The access hook refuses them for every session and worker. `operator_only` stays as the same thing in words for a person.

**The design system and the toolset.** `design` holds the design system's folder (`system`) and the design tool (`tool`); the delivery workflow runs its two design steps only when it is set. `toolset` holds the project's reader, its code navigation tools and whether it keeps a code graph.

**Folders a session writes itself.** Under `local/`, the hook leaves `work/`, `exports/`, `spikes/` and `reflection/` open to writes. Everything else under `.adlc/` is the command's.

**The stop file.** While `.adlc/local/stop` exists the access hook refuses every tool call except a worker's hand-back. The operator creates it to halt a run and removes it by hand. The hooks also keep two small files of their own under `local/`: `ports.json` and `handbacks.json`.

**Names.** A service, a gate and an environment are named with letters, digits, `-` and `_`, because a field is addressed by a dotted path. A service may also carry `runnable` (whether there is an app to start, which the delivery workflow reads). An environment under `access` may carry `tool`.

Allowed values. `layers`: `unit`, `integration`, `e2e`, `image`. `phase`: `qualify`, `scope`, `discovery`, `design`, `handoff`, `monitoring`, `iteration`. `autonomy`: `assisted`, `delegated`, `rewired`, `orchestrated` (the published ladder's outer steps, ad hoc and AI-native, are not states a project scaffolds into). `risk.tier`: `low`, `medium`, `high`.

## The readiness verdict

`adlc ready --epic <id>` reads the profile and writes `local/readiness/<date>-<epic>.json`. The verdict is `yes`, `yes-if` or `no`. The same verdict is written as one line on the epic's page, because the team needs it and `local/` is not shared.

```json
{
  "schema": "adlc.readiness/1",
  "epic": "EPIC-901",
  "date": "2026-12-19",
  "verdict": "yes-if",
  "services": ["web"],
  "gaps": [
    { "field": "discovery.baseline", "why": "no measured baseline", "owner": "the operator", "blocks": false },
    { "field": "access.staging.read", "why": "what an agent may read in staging is not set", "owner": "the operator", "blocks": false }
  ],
  "accepted_by": null,
  "accepted_on": null,
  "line": "Readiness 2026-12-19: yes-if, 2 gap(s)"
}
```

Rules for the first version. A run does not start on `no`; it starts on `yes-if` only after a person's name is recorded in `accepted_by` (`adlc ready --epic <id> --accept "<name>"`). A `no` cannot be accepted. The command exits 0 when a run may start and 1 when it may not. `--services` names the services the epic touches; without it every service is checked.

The table lists what gives each kind of gap.

| Gap | Blocks |
|---|---|
| A required field is absent (the list below) | Yes |
| No service is described, or the epic touches one the profile does not describe | Yes |
| A service's folder does not exist, or its `layers` are not set, or it has no gate command | Yes |
| A service has a `unit`, `integration`, `e2e` or `image` layer and no gate command of that name | Yes |
| A gate command was never run (`verified` is null) | Yes |
| A gate command was last run longer ago than `facts.recheck_days` (90 by default) | No |
| `discovery.baseline`, `discovery.target` or `models` is absent | No |
| An environment other than `local` has no `read` line | No |

`line` is the one line the epic page carries. When `wiki/changes/<epic>/<epic>.md` exists, the command writes it as the one readiness line of the page's `Gates` section, replacing an earlier one.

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

Statuses of a run: `created`, `running`, `paused`, `completed`, `failed`, `aborted`. A resumed run does not repeat a completed step and does not re-decide a branch already taken. A run's id is the date, the story (or the epic, or the workflow) and a number. A story has one open run at a time. Beside the fields above the state holds who chose the workflow, whether the project's edits applied, the readiness at the start, each fan-out's items and each gate's round.

## A fact

One object per line in `local/facts.jsonl`. The form follows the platform's published memory format.

```json
{"schema":"adlc.fact/1","id":"f-0042","subject":"testing","fact":"The e2e suite needs PORT=4110.","reason":"A run without it recreated shared containers.","citations":[{"type":"file","path":"services/<service>/e2e.config.ts","lines":[12,18]}],"stored":"2026-12-19","recheck":"2027-03-19","scope":"vault"}
```

A citation is a file with a line range, a wiki page with an optional section, or a session reference for the operator's words. On the command line: `--cite file:<path>[:<from>-<to>]`, `--cite "page:<page>[#<section>]"`, `--cite session:<ref>`. A file path is relative to the vault root and must stay inside it; a page is found by its path under `wiki/` or by its file name.

- `adlc facts add` refuses a fact with no citation, or with one that does not resolve when it is stored.
- `adlc facts check` lists facts with no citation, a citation that no longer resolves (the file is gone, or shorter than the cited lines; the page or its section is gone), or a re-check date in the past. It exits 1 when it lists any.
- `adlc facts confirm <id>` gives a fact a new re-check date and a `confirmed` date, and refuses when its citation no longer holds. Reading a fact (`list`, `check`) changes nothing.
- `adlc facts expire <id>...` drops facts by id; `--due` drops every fact past its date.
- A line that is not JSON or does not fit the schema is reported by `check`, and every command that rewrites the file stops until it is fixed.

## The index

`local/index.json` is rebuilt from the pages by `adlc index build`. It is never committed and never merged.

```json
{
  "schema": "adlc.index/1",
  "built": "2026-12-19T09:00:00Z",
  "ids": {
    "FR-101": { "kind": "requirement", "page": "capabilities/Borrow a book.md", "section": "FR-101 Borrow an available book", "title": "Borrow an available book", "status": "implemented", "capability": "Borrow a book", "since": "EPIC-901", "base": "3f9a1c" },
    "US-901": { "kind": "story", "page": "changes/EPIC-901/US-901/US-901.md", "title": "Let a member hold up to five loans", "epic": "EPIC-901", "status": "in-progress", "services": ["web"], "records": ["contract.md"], "service_records": { "web": ["services/web/wiki/changes/EPIC-901/US-901/review.md"] }, "changes": [{ "op": "MODIFIED", "id": "FR-101", "capability": "Borrow a book" }] }
  },
  "registers": { "requirements": ["FR-101"], "stories": ["US-901"], "bugs": [], "epics": [], "decisions": [], "approvals": [], "tests": [] },
  "capabilities": [{ "title": "Borrow a book", "page": "capabilities/Borrow a book.md", "status": "live", "domain": "Lending", "requirements": ["FR-101"] }]
}
```

## The manifest and an older vault

`local/manifest.json` says, for each file under `.raw/`, its hash when it was ingested, the source page written from it and the date. `adlc sources status` compares it with the files: new, changed, ingested, or gone. `adlc sources record <file> --page <page>` writes the entry and puts `source_file` and `source_hash` into the page's frontmatter, so a second operator's `adlc sources rebuild` can make their own manifest from the pages (decision D12). A source page with no file, such as one written from a web page, is not in the manifest.

`adlc sources vault <folder>` reads an older vault given as a source: every page with an id, in its frontmatter or at the start of its file name, by kind. With `--missing` it lists the requirement ids this wiki does not hold and exits 1 while there are any. `adlc sources drop <id> --why "..." --by "<name>"` records that a person chose not to carry one over; the manifest keeps who and why.

`adlc index capabilities` lists the capability pages. Its three checks serve a discovery run: `--baseline` notes the pages at the start, `--none-new` fails when one was written since, `--match-run` fails unless the pages are exactly the list the run approved.

## The command

One command on the path, `adlc`, with subcommands. Each prints plain text for a person and takes `--json` for a tool. Exit code 0 is success, 1 is a finding, 2 is bad input.

| Subcommand | What it does |
|---|---|
| `adlc init` | Create `.adlc/`, the ignore line, the git attribute lines, an empty profile and the wiki tree. Safe to run again: it keeps what exists. It refuses a `.gitignore` that ignores all of `.adlc/` |
| `adlc profile show [<path>]` | Print the profile with who gave each value, or one field |
| `adlc profile set <path> <value> ...` | Set fields by dotted path, several pairs in one call; a value is JSON or a bare word; `--by measured` for a value a script measured; `--unset <path>`. Nothing is written when the result would not fit the schema |
| `adlc profile validate` | Check the profile against its schema |
| `adlc profile verify-gates` | Run each gate command once and stamp the ones that exit 0; `--service`, `--gate`, `--timeout` |
| `adlc ready --epic <id>` | Write the readiness verdict; `--services`, `--accept`. `--last` prints the verdict on record and computes nothing |
| `adlc index build`, `resolve <id>`, `register <name>`, `board`, `next <prefix>`, `status <id> <status>` | Build the index; print where an id lives; print a register or the board; print the next free id; set a story's or an epic's status on its page; setting the last open story of an epic to `done` closes the epic and moves it to the archive in every wiki, and refuses when an archive folder of that name is already there. `glossary [<term or id>]` prints the project's definitions: the id families, the domains with their capabilities and terms, one line for every id; `--out` writes them as a page under `local/exports/`. `change <epic>` prints an epic with its stories and every record of each, and `capabilities` lists the capability pages |
| `adlc delta check`, `merge` | Check a change's requirement delta against its base; merge it into the capability pages |
| `adlc run start`, `next`, `record`, `exec`, `gate`, `status`, `resume`, `abort`, `list`, `workflow` | Drive a run's state from a workflow |
| `adlc handback check --worker <name>` | Check a worker's report: fields, record paths, exit codes |
| `adlc hook <event>` | Run one of the plugin's hooks on the event read from standard input: `pre-tool-use`, `subagent-start`, `subagent-stop`, `session-start`, `stop` |
| `adlc footprint snapshot`, `check`, `diff`, `restore`, `clean` | The build snapshot and footprint check, with the service's folder and test globs taken from the profile. The work is still done by `build_snapshot.py`, loaded from its file |
| `adlc work path <story>` | Print a story's workspace folder, creating it |
| `adlc work clean <story>` | Empty a story's folder. `--path` takes a folder inside the workspace, `--all` every story's folder. Any path that resolves outside `.adlc/local/work/` is refused, a link is removed and never followed |
| `adlc work size [<story>]` | Files and bytes per story folder |
| `adlc work copy <source> <story>` | Copy a tree into a story's folder without cache folders (`node_modules`, `.git`, `.next`, `.venv`, `target` and the like; `--exclude` adds one) and without env files (`.env.example` is kept) |
| `adlc facts add`, `list`, `check`, `confirm`, `expire` | The fact store |
| `adlc sources status`, `record`, `rebuild`, `vault <folder>`, `drop <id>` | What was ingested from `.raw/`, and what an older vault holds (below) |
| `adlc lint` | The writing check, the page-history check, the check that a link by id resolves. `--only commercial` runs the check for commercial terms and `--only questions` the check for a story that carries a blocking question; neither is part of the default. The redaction check is not in it yet |

A subcommand finds the vault as the nearest folder upward that holds `.adlc/`, or takes `--vault`. The schemas are checked by a validator in the package that supports the keywords the schemas use and stops on any other keyword, so a schema cannot ask for a check that is not made.

**The operator's corrections** are one file, `local/reflection/corrections.md`, written by the `close` skill: a line per correction with the date, what happened, their words and a session reference. A correction that is in the file twice is offered as a line for `AGENTS.md`. Ruled on 2026-12-19.

## Not decided here

- Whether the ingest manifest is rebuilt from the source pages for a second operator.
- The exact required-field list and the readiness rules are proposed defaults, built as written above.
- A fact's id is the highest id in the file plus one, so the id of a dropped last fact is used again. Whether that matters waits for a use that keeps ids outside the file.
