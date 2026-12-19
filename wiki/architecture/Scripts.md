---
type: module
title: "Scripts"
path: "skills/*/scripts/, bin/"
created: 2026-10-22
updated: 2026-12-19
tags:
  - architecture
  - module
  - scripts
status: active
related:
  - "[[Plugin architecture overview]]"
  - "[[Skills and routing]]"
  - "[[Wiki maintenance edits blocked in ADLC vaults]]"
  - "[[Operating model for adlc 1.3.0]]"
---

# Scripts

Twenty-one Python scripts, standard library only, each beside the skill that owns it, plus five shell scripts under `bin/`. A script exists wherever a check or a rewrite has to be deterministic: a prompt may miss a dead link, a script does not. The scripts are also the reason the permission profile works in auto mode: `permissions.md` allow-lists each script by path, so the routine operation never needs an ad-hoc `sed` that the profile would deny ([[Wiki maintenance edits blocked in ADLC vaults]]).

## Inventory

| Script | Owner | Does | Run by |
|---|---|---|---|
| `glossary.py` | `wiki` | `build` regenerates the glossary's id entries from the Registers table in the page; `link --apply` links first mentions; `build --check` is the lint. Own-page ids take `ID Title` and `ID-slug` filenames; an id two pages start with goes to the one that matches its family's folder and `type:`, with an `id-clash` line, else it is not linked (exit 1). Vault tests in `test_glossary.py` | the scaffold, the ADLC and Mode B passes, `wrap-up`, `wiki-lint` 8d |
| `page_history_check.py` | `wiki` | Lists history kept inside pages and folders without a linked changelog; writes nothing | `wiki-lint` 8b and 8c, `wrap-up` 6a, the epic close |
| `relink.py` | `wiki` | Repoints wikilinks from one page to another across a vault, aliases and anchors kept, the escaped pipe of a table cell included; 4 tests in `test_relink.py` | the epic close (ledger into as-built page), `wrap-up` |
| `upstream_redact_check.py` | `wiki` | Flags tracker ids, sprint tokens, ledger names, hashes, URLs, source paths and vault names in an upstream report or a plugin page | `/adlc upstream` before an export; this repo before a commit |
| `guard_env.py` | `wiki` | PreToolUse hook: blocks any tool call that reads an env file or prints resolved configuration; `.env.example` and commit / PR message text stay allowed. Payload tests in `test_guard_env.py` | the vault's `.claude/settings.json`, copied there by the scaffold |
| `okf_export.py` | `wiki` | Renders the vault as an Open Knowledge Format bundle | by hand, for sharing ([[Open Knowledge Format]]) |
| `toolset.py` | `wiki` | `show` resolves the vault's `Toolset:` block with its defaults (one `key=value` per line, or `--key` for one); `check` says which chosen tools are installed, each with its install line, and for the IDE server whether the IDE answers an MCP initialize; `detect` proposes a block from what the machine has; `code-wiki <svc>` prints a service's code wiki path for the vault's layout (`services/<svc>/wiki/` or `service-wikis/<svc>/`). `check` also covers the layout (`/services/` ignored, worktrees present), ub-mode (skill and three tool virtualenvs) and TokenEconomizer. Reads MCP server names and the IDE server's URL only. Parser tests in `test_toolset.py`. Since 1.3.2: `hint` (which skill does which wiki job and how to search here; `--hook SubagentStart` for the hook JSON), `wiki-block` (the section the plugin owns in an `AGENTS.md`, between two markers; `--write`, `--check`), `allow` (the permission lines the toolset needs, each present or missing), `survey` (a service's file types against what Semble indexes); 22 tests | the scaffold (step 3a), `/adlc` Step 0, the `graphify-ingest` and `graphify-update` gates, `wiki-faq` answers, the session and subagent hooks, `/project-profile`, `wiki-lint` 6d |
| `board.py` | `wiki` | Renders the team's board, `wiki/board.md`, from the frontmatter of every `user-stories/` page: one section per status, one card per story (kind, size, priority, services, feature, epic, sprint, release), and a done-against-total table per epic and per release; `--check` exits 1 when the page is stale; writes `board.base` beside it under `reader: obsidian`. Idempotent (its `updated:` is the newest story's). Tests in `test_board.py` | `/adlc` Step 2.8 (every story close) and the epic close, `wrap-up` 6, `wiki-lint` 6b, the scaffold and the migration |
| `records_check.py` | `wiki` | Lists where a roll-up has drifted from the planning records: a run-ledger marker that disagrees with the story's `status`, a ledger line that says what a story waits for, a work-item id named in a ledger, mission control, `hot.md` or a recent log entry that has no page. Writes nothing; 7 tests in `test_records_check.py` | `/adlc` at every story close, `wrap-up` step 6, `wiki-lint` 6c |
| `commercial_check.py` | `wiki` | Lists commercial terms of a statement of work copied into pages: effort, team size, hiring and rates as `fix` findings, money amounts and budget words as `review`. Writes nothing; 6 tests in `test_commercial_check.py` | the dispatcher after every BA worker report, `wrap-up` step 6c |
| `migrate_1_3.py` | `wiki` | Moves a 1.2.0 vault to the 1.3.0 model: the new folders with their indexes and changelogs, the ignore lines, epic pages out of `sprints/`, gate pages renamed to the artifact names with `relink.py`, `kind` and `history` on the stories, the `## How we work` section and `catalog-info.yaml`, then the board. Dry run by default, idempotent. Tests in `test_migrate_1_3.py`; dry run and apply checked on a copy of a co-located vault (20 actions) | the operator, once per vault, from `migration-1.3.md` |
| `build_snapshot.py` | `adlc` | Snapshots the build as a git ref and checks the tester's footprint against it: test-support folders count as test files, an identical rewrite of a file that is not app source is a note, `--builder-paths` names a parallel builder's paths; `diff` prints snapshot to working tree with untracked files and without the code wiki. Tests in `test_build_snapshot.py` | the story loop, after builder and after tester |
| `lint_graph.py` | `wiki-lint` | Graph-layer checks: label and title drift, stale labels, orphan community pages, graph staleness against the source files | `wiki-lint` |
| `build_index_json.py` | `wiki-query` | Writes `wiki/index.json`, the machine-readable locator for large vaults; `--services` adds the code wikis of either layout (`services/*/wiki`, `service-wikis/*`) | `wiki-query` large-vault mode, `wrap-up` |
| `chunks.py`, `merge.py`, `regenerate.py` | `graphify-ingest` | Plan the extraction chunks; merge AST and semantic JSON and re-cluster; regenerate the report, `wiki/code/` and the hot-cache snapshot from the labels | `graphify-ingest` |
| `detect.py`, `update.py`, `guards.py` | `graphify-update` | Detect what changed since the last run, leaving out what git ignores; apply the incremental update with labels preserved, refusing (exit 3, nothing written) a merge that loses more of the graph than the change explains. `guards.py` holds the ignore filter and the shrink check, 8 tests in `test_guards.py` | `graphify-update` |
| `usage_report.py` | `wrap-up` | Rolls token usage up from the host's session transcripts into `wiki/meta/usage.md` | `wrap-up` |
| `tells_check.py` | `technical-writer` | Finds the patterns of machine-written text a regular expression can see (`references/ai-tells.md`); skips frontmatter, code, quoted text and the target of a wikilink (dash and curly-quote rules); a top heading equal to the filename or the frontmatter `title` is the page's name; exit 1 on a `fix` finding. Tests in `test_tells_check.py` | `technical-writer` on every page it writes, `wrap-up` 6b, `wiki-lint` writing check |
| `bin/add-service-worktree.sh` | plugin | Adds one service to a `layout: worktrees` vault: ignores `/services/`, checks the service branch out as a worktree (an orphan branch when new), seeds `service-wikis/<svc>/`; commits nothing | the operator or the scaffold, once per service |
| `bin/setup-ub-mode.sh`, `bin/ub-tool.sh` | plugin | Copy the ub-mode skill into the vault and clone crapper, dryer and mutator into `tools/` at pinned commits, each with a virtualenv; `ub-tool.sh` becomes the vault's `scripts/tool.sh`, which finds the interpreter on Windows and Unix | the operator or the scaffold, once per vault with `engineering: ub-mode` |
| `bin/setup-graphify.sh` | plugin | Installs the graphify library into a compatible Python and pins the path for a project | the operator or `graphify-ingest`, once per project; skipped while the pinned interpreter imports graphify |
| `bin/setup-team.sh` | plugin | The joining checklist's files: `CODEOWNERS` from the `Roles:` block, `CONTRIBUTING.md` from `## How we work`, a pre-commit hook that runs `gitleaks protect --staged`; never overwrites, installs nothing | the operator or the scaffold (step 8a) when a second person joins |

## Conventions

- **Standard library only, exit codes fixed**: 0 clean, 1 findings, 2 bad input. A skill reads the code, not the prose.
- **Dry run by default** for anything that writes (`glossary.py link`, `relink.py`); `--apply` writes.
- **The vault is an argument** (`--vault .`), never the current directory by assumption; the one hook that runs before the plugin loads is anchored on `$CLAUDE_PROJECT_DIR` ([[Env-guard hook path is relative to the working directory]]).
- **A script's docstring is its documentation.** The reference that introduces a rule points at the script; the script's header repeats the usage.
- **Field-checked before release** on a copy of a reporting vault when a script answers an upstream report; the question page records the numbers.
