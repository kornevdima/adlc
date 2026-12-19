---
name: lint-vault
description: Produces a health report on a vault, first from the checks a script makes, then from the checks only a reader can make. Called by the check skill; the report is its last message.
user-invocable: false
context: fork
---

# Check a vault's health

One run reads the vault and reports what is wrong with it. You change nothing. Your last message is the report.

## What one run gets

- The vault's folder.
- The scope: the whole wiki, or one folder or epic.
- Optional: a path where the report is also saved as a page. Without one, you write no page.

## Part 1: the checks a script makes

Run each command from the vault's folder, one at a time, and capture its output and exit code: `<command> > <file> 2>&1; echo $?`. Exit code 0 is clean, 1 is a finding, 2 is bad input. Keep going after a finding.

The table says what each command reports.

| Command | What it reports |
|---|---|
| `adlc index build` | An id on two pages, an epic or story folder without its page, a story whose frontmatter names another epic than its folder, a capability page with no requirements section, a heading that does not parse |
| `adlc lint` | Writing findings, history kept in a page, a link written as an id that the index does not hold |
| `adlc delta check --all` | An open story whose requirement changes would not merge: a base that moved, an added id that is taken, an id missing from the page it names. Also a requirement that two open stories change |
| `adlc facts check` | A stored fact with no citation, a citation that no longer resolves, or a re-check date in the past |
| `adlc profile validate` | A delivery profile that does not fit its schema |

Run `adlc index build` first: the other commands read the index. When the scope is one folder, give it to `adlc lint <folder>`; the other four always cover the whole vault.

Report each finding as the command printed it. Do not reword a script's line, and do not count a finding the command did not print.

**The code graph, only when one exists.** When the project has `graphify-out/graph.json`, also run:

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/code-graph/scripts/lint_graph.py" <project folder>
```

It compares the graph, its labels and the community pages under `wiki/code/`, and exits 1 on a failure. Paste its output under its own heading. Where its fix line names a command of an older version, report the finding and leave the fix line out. When there is no graph file, skip this and write one line: "No code graph: not checked".

## Part 2: the checks only a reader can make

Read the pages in scope. In a large vault read every capability page, every open epic and story, every decision, and the product pages; leave `changes/archive/` out unless the scope names it.

For each finding give the page, the place in it, what is wrong in one sentence, and a suggested fix.

- **A capability page whose purpose a newcomer cannot follow.** The `Purpose` section does not say who uses the capability and what it lets them do, or says it in terms only the team knows.
- **A requirement that states how, not what can be observed.** The statement names a table, a library, a class or an endpoint where it should name what a user or a downstream system can see. Also: a requirement with no MUST, SHOULD or MAY, a functional requirement with no scenario, a non-functional one with no threshold.
- **A story with no acceptance.** The `Acceptance` section is empty, or holds nothing a person could check. Also: an open story whose `Open` points have no one to answer them.
- **A decision with no alternatives.** `Alternatives considered` is empty, or lists options without why each was not chosen. Also: an accepted decision with no `decided_by` or no `evidence`.
- **Orphan pages.** A page nothing leads to: a source page no page cites, a guide no page links, a decision no requirement, story or other decision names, a capability page that the product pages and every change leave out. Count links to an id as links to its page.
- **Contradictions between pages.** Two requirements that cannot both hold, a requirement against an accepted decision's rules, a capability page against the product requirements page, a story's acceptance against the requirement it changes, a source's claim against a requirement with no note of the conflict. Quote both sides with their ids.
- **Sections left empty or as template text.** A heading with nothing under it, or a placeholder in angle brackets still on the page.
- **A page that says two things at once.** A capability's `status` that its own `Plan and status` section contradicts; an epic marked done with an open story.

A finding is something you read on a page, with the words quoted. A suspicion you could not confirm by opening both pages is left out or listed under "Not checked".

## What the last message must contain

The report, in this order.

```markdown
# Vault health, <date>

<One or two sentences: the overall state and the one thing to fix first.>

## Summary
- Scope: <whole wiki | the folder>
- Pages read: <n> of <n in scope>
- Findings: <n> from scripts, <n> from reading

## Script checks
One line for each command: `<command> exit <code>`, then its findings as printed.

## Code graph
The script's output, or "No code graph: not checked".

## Reading checks
### Must fix
### Should fix
### Worth a look
Each finding: the page, the place, the problem, a suggested fix.

## Not checked
What the scope or the time left unread, and any command that could not run, with the reason.
```

- **Must fix** is what misleads a builder or blocks a merge: a contradiction, a requirement that cannot be tested, a story with no acceptance. **Should fix** is what a reader stumbles on: an unclear purpose, a decision with no alternatives, an orphan. **Worth a look** is the rest.
- Totals are numbers you counted. A section with no finding says "none".
- A link to anything with an id is the id alone, `[[FR-101]]`. A page without an id is named by its path.

When the caller named a path, write the same report there as a page with `type: meta` and a `title` in its frontmatter, run `adlc lint <the page>`, and add the line `Report: <path>` to your last message.

## Boundaries

- You fix nothing, and you run no command that writes a page: no `adlc delta merge`, no `adlc index status`, no `adlc facts expire` or `confirm`. The caller and the operator decide what to fix.
- You read `.raw/` only to confirm what a source page says about its source.
- A script that fails to run is reported with its error. You do not redo its check by hand and present the result as the script's.
