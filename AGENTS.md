# adlc: instructions for agents

This repository is a Claude Code plugin and, under `wiki/`, a wiki about the plugin. The plugin is at version 3. Its own wiki is still in the version 1 layout: a hot cache, a log, per-folder indexes and changelogs.

## Where things are

The table lists each folder and what it holds.

| Folder | Holds |
|---|---|
| `adlc/`, `bin/adlc` | The command: one Python package, standard library only, with its tests in `adlc/tests/` and the check scripts in `adlc/checks/` |
| `schemas/` | One JSON Schema per file under a vault's `.adlc/` |
| `workflows/` | The four workflows, as JSON |
| `hooks/hooks.json` | Five hooks, each `adlc hook <event>` |
| `skills/` | Twelve operator skills and sixteen technical ones (`user-invocable: false`) |
| `agents/` | Eight worker definitions |
| `references/`, `templates/` | Method documents loaded by route; what a vault is given |
| `evals/` | Cases for `claude plugin eval`, and the fixture vaults |
| `wiki/` | The plugin's own knowledge base; `wiki/architecture/` describes the plugin as built |

## Before you change anything

1. Read `wiki/hot.md` for the recent context.
2. For how the plugin is built, read `wiki/architecture/_index.md` and the page for the part you touch, before the source.
3. For why it is built that way, `wiki/questions/Proposed architecture for project scaffolding and rule enforcement.md` and the four `ADLC v3 spec` pages beside it.

## Rules for a change

- **Run the tests:** `python3 -m unittest discover -s adlc/tests -t . < /dev/null`. They cover the command, the hooks, the check scripts and the prompts. Then `python3 adlc/checks/budgets.py`.
- **A script has tests beside it.** Standard library only.
- **A prompt holds a role, steps, a report shape and boundaries.** No story of an incident, no rule a hook or a check already holds, no rule for a tool the profile does not name. The budgets: 6 KB for a worker, 12 KB for a skill, 8 KB for a vault's `AGENTS.md`.
- **A rule that a check can hold is a check.** Add it to a hook, a gate or a script before you add a sentence.
- **Never run a command that writes inside a fixture.** The tests copy `evals/_fixtures/v3-library/`; work on a copy.
- **A skill's frontmatter** uses `name`, `description`, and where they apply `user-invocable: false` and `context: fork`. Nothing else.
- **The as-built pages follow the code.** A change to a part updates its page under `wiki/architecture/` and adds a row to `wiki/architecture/_changelog.md`.
- **The operator commits.** Ask first. No co-author trailer. This repository's commits use the identity in its own git config.

## Writing for the operator

Every reply, change report and wiki page a person reads follows `references/writing-style.md`. In short: lead with the answer; say what changed and where, in plain words, with the id in brackets after the words, never an id alone; every code explained where it first appears; a lead-in before every table; totals as numbers; one line for what is assumed or was not verified; no recap of the request and no filler. Check a page with `python3 adlc/checks/tells_check.py <file>`.

## Reports from vaults

Reports from vaults that use the plugin arrive in `.raw/upstream/` (by hand; git ignores `.raw/` here, so a report stays on the machine it was delivered to) or as issues titled `[upstream]`. File each as a page under `wiki/questions/` with `upstream: [<vault key>/UP-nnn]`. A release that ships a fix adds a row to `references/upstream-shipped.md`.

**Redact at filing** (`references/adlc-upstream.md`, "On the plugin side"): a page, a log line or a shipped row carries no tracker ids, ledger or record page names, line numbers, commit hashes, addresses, concrete source paths, product or feature names, or a vault's folder name. A vault is its opaque key only. Before committing, run `python3 adlc/checks/upstream_redact_check.py --names "<the vault's names>" <touched files>` and fix every hit. Examples in the plugin's own files use an invented lending library.

## This repository's wiki

`wiki/` is opened as an Obsidian vault from the project root. A page there shows the current state; its history goes in the folder's `_changelog.md`. `wiki/log.md` is append-only, newest first. `wiki/hot.md` is rewritten at the end of a session. `.raw/` holds sources and is never changed.

## Reference

- The pattern the wiki follows: [`references/llm-wiki-pattern-spec.md`](references/llm-wiki-pattern-spec.md).
- What a reader of a vault can rely on: [`references/reader-contract.md`](references/reader-contract.md).
