---
type: synthesis
title: "Single plugin defects from a vault's occurrence table"
created: 2026-12-19
updated: 2026-12-19
tags:
  - adlc
  - scripts
  - workers
  - upstream
status: resolved
related:
  - "[[Scripts]]"
  - "[[Workers and the dispatch pipeline]]"
  - "[[Skills and routing]]"
  - "[[Glossary reads story families as id clashes]]"
  - "[[BA workers copy commercial terms from a statement of work]]"
  - "[[Loop state read from roll-ups instead of the planning records]]"
  - "[[Upstream channel from vaults to the plugin]]"
---

# Single plugin defects from a vault's occurrence table

**Opened from** the occurrence table of a co-located vault's ledger (`vault-f`), read directly on 2026-12-19. An occurrence is a single event and has no report key. The operator asked to review the table with the entries, so each row was checked against the plugin and fixed where the plugin was at fault.

**Outcome:** all twelve rows led to a change in 1.3.1. One row held two findings (the table below has thirteen lines), and the second of them could not be reproduced.

## The rows and what changed

Each row is one event the vault saw; the second column is the change in the plugin.

| What the plugin did | Change in 1.3.1 |
|---|---|
| `relink.py` missed a link whose alias pipe is escaped, the form a link takes inside a table cell | The link pattern accepts the escaped pipe and keeps it; `test_relink.py` is new, 4 tests |
| `build_index_json.py --help` printed nothing and rewrote the index | The script parses its arguments: `--help` and an unknown flag stop before anything is written; 2 new tests |
| `tells_check.py` reported as must-fix the first heading of a page whose title is a name in title case and equals its filename | A level-1 heading equal to the filename is the page's name and is not checked for title case; 1 new test |
| The same check flagged the hot cache on every run | The hot-cache template prescribed title-case headings. The template (the `wiki` skill), the three session hooks and the graph snapshot writer now use sentence case |
| `detect.py` of `graphify-update` did not read `.gitignore`: more than 20,000 files under an ignored dependency folder counted as changed code, and document chunks were planned for an ignored bundle | The scan leaves out what git ignores (a tracked file is always kept) and a longer list of folders; it prints how many were left out, and above 500 files the folders they come from |
| `update.py` pruned the changed files and put fewer nodes back: a fifth of the nodes and more than half of the edges gone after a release that added code, reported as "Update done". The run used an interpreter pinned for another project | Before it writes, the script compares the merged graph with the one on disk and stops with exit 3 when the loss is more than the change explains; `--allow-shrink` for a real removal. It prints its interpreter. The skill says to resolve the pin per project. `guards.py` holds both checks, 8 tests |
| A BA worker asked to rename a page wrote a second page and left the old one as a stub with an invented type and status | The worker reports `Rename needed`; the dispatcher renames and relinks |
| A BA worker set a gate line to "go" after a change record was approved | A gate line is the dispatcher's; the worker reports `Gate evidence` |
| A BA worker asked to recount by script, with no shell, counted by search and carried old figures over | The worker marks the figures `[RECOUNT]` and reports `Count needed`; the dispatcher counts |
| Six of eleven BA workers applied a method without opening its document | The method documents are read before the first page; the report lists each as read or not read, and a deliverable written without one is reported as such |
| The operator asked to "run the product workflow"; the only skill with "product" in its name is the tool and vendor governance skill, and no route named the BA pass | A row in `routes.md`, the trigger phrases on the `wiki` skill, and a line in the governance skill's description that it is not the BA workflow |
| A builder ran a `test` script that was a watcher; it never exited and was reported green from its log | Builder, tester and verifier read the script first and run the one-shot form; the loop does not accept a result from a process that did not exit |
| A reviewer's whole message was one placeholder word although its record was complete | The reviewer's last message is the report in full; when a complete record exists, the dispatcher reads the verdict from it and asks only for missing exit codes |

## Not reproduced

The same row as the title-case finding said the check flags an emoji that the hot-cache format itself uses. No template, hook or script in the plugin writes an emoji into the hot cache, and the reporting vault's hot cache has none today. The check is unchanged.

## Open

- These rows have no key, so the vault's upstream check cannot close them. The vault reads this list after it updates and strikes the rows by hand.
- The graph guard was tested as a function and end to end on the small demo fixture (a refused run leaves the graph untouched). Its thresholds were not tried on a project of the size that showed the loss.
