---
type: changelog
title: "Architecture changelog"
created: 2026-10-22
updated: 2026-12-19
tags: [changelog, architecture]
---

# Architecture changelog

Change history for pages in this folder. Pages show the current state only; history goes here, newest first.

| Date | Page | Change |
|---|---|---|
| 2026-12-19 | [[Scripts]], [[Workers and the dispatch pipeline]] | 1.3.3: `build_snapshot.py` knows test-support folders, notes identical rewrites of files that are not app source, takes `--builder-paths` and has a `diff` command, with tests; `tells_check.py` skips wikilink targets and a top heading equal to the frontmatter title; one rule on editing app code in the reviewer, the verifier, the deploy worker and the scope analyst (vault-a/UP-028, vault-a/UP-029, vault-g/UP-001, vault-g/UP-002) |
| 2026-12-19 | [[Skills and routing]], [[Workers and the dispatch pipeline]], [[Hooks and host adapters]], [[Scripts]] | 1.3.2: `wiki-query` `locate` mode as the search entry point; the Skill tool and one shared wiki section in every wiki-touching worker; the session-start hint and the subagent-start hook; `toolset.py` `hint`, `wiki-block`, `allow`, `survey`; `/project-profile` review, rule files and tool configuration ([[Wiki work through skills, Semble search and rules as files]]) |
| 2026-12-19 | [[Scripts]] | 1.3.1: `records_check.py`, `commercial_check.py` and `guards.py` added (twenty-one scripts); `relink.py` takes the escaped pipe; `detect.py` leaves out what git ignores and `update.py` refuses an unexplained shrink; `glossary.py` reads multi-part ids ([[Glossary reads story families as id clashes]]) |
| 2026-11-09 | [[Evals]] | The 1.3.0 release run on macOS: eleven `input_match` graders anchored on `"file_path"` (the whole tool input is matched, content included), the `wiki-ingest/single` trace judge replaced by three file graders, the clean-lint rubric says WARN and INFO rows are fine; the two `network` cases documented as unable to pass in the runner's sandbox |
| 2026-11-08 | [[Workers and the dispatch pipeline]], [[Scripts]], [[Shared references]], [[Skills and routing]], [[Use cases and modes]], [[Evals]] | 1.3.0, the operating model ([[Operating model for adlc 1.3.0]]): the work records in `frontmatter.md` (story with `kind` and loop-written dates, epic, sprint, release, decision evidence), `records.md` (four decision levels, How we work, machine file, `catalog-info.yaml`), `routes.md` and the spike pipeline with the seventeenth worker `spike`, `board.py` and `migrate_1_3.py` with tests, `ba-prd.md`, the architecture worker rewritten around artifact pages and gates as decision lines, the acceptance rule, the correction log without quotes and `.raw/reflection/`, the joining checklist with `bin/setup-team.sh`, four new eval cases |
| 2026-11-08 | [[Workers and the dispatch pipeline]], [[Scripts]] | The delivery loop, `wrap-up`, `wiki-query` and `wiki-lint` follow the `layout` and `engineering` keys: the code wiki path and the ub-mode definition of done ride in the packets, a story makes two commits under worktrees, `build_index_json.py` walks `service-wikis/*` beside `services/*/wiki` (2 tests); `tells_check.py` skips `log.md` |
| 2026-11-08 | [[Scripts]], [[Shared references]] | 1.2.0: three new `Toolset:` keys (`layout`, `engineering`, `cost`) in `toolset.py` with `code-wiki`; `tells_check.py` in `technical-writer`; `bin/add-service-worktree.sh`, `bin/setup-ub-mode.sh`, `bin/ub-tool.sh`; references `service-worktrees.md` and `engineering-ub-mode.md` |
| 2026-11-04 | [[Skills and routing]], [[Workers and the dispatch pipeline]], [[Scripts]], [[Shared references]], [[Use cases and modes]] | `idea` (the JetBrains IDE's MCP server) as a fourth `code-nav` value: worker read tools, `toolset.py check` probes the IDE, playbook in `toolset.md` |
| 2026-11-04 | [[Plugin architecture overview]], [[Skills and routing]], [[Shared references]], [[Workers and the dispatch pipeline]], [[Scripts]], [[Use cases and modes]] | 1.1.0: the vault `Toolset:` block (reader, code navigation, design tools); `toolset.md` and `toolset.py` added; sixteenth worker `feature-designer`; Obsidian and graphify become defaults the skills read, not requirements |
| 2026-10-23 | [[Scripts]] | `glossary.py` settles ids shared by two filenames, reads `ID-slug` filenames, resolves register owners by path; vault tests added (vault-d/UP-004, 1.0.9) |
| 2026-10-22 | [[Hooks and host adapters]], [[Scripts]] | Env guard skips message text and literal heredocs; payload tests added (vault-a/UP-024, 1.0.9) |
| 2026-10-22 | [[Plugin architecture overview]], [[Skills and routing]], [[Shared references]], [[Workers and the dispatch pipeline]], [[Hooks and host adapters]], [[Scripts]], [[Evals]], [[Use cases and modes]], [[Release and upstream flow]] | Folder created at plugin version 1.0.9: as-built description of the plugin, split out of the README |
