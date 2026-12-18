---
name: wiki-lint
description: >
  Health check the Markdown wiki vault. Finds orphan pages, dead wikilinks, stale claims,
  missing cross-references, frontmatter gaps, empty sections, AND graph-layer drift
  (label/title mismatches, stale labels.json, orphan community pages, graph staleness vs
  source files). Creates or updates a dashboard: Dataview queries and a canvas map with `reader: obsidian`, a Markdown page for other readers.
  Triggers on: "lint", "health check", "clean up wiki", "check the wiki", "wiki maintenance",
  "find orphans", "wiki audit", "lint the graph".
---

# wiki-lint: Wiki Health Check

Run lint after every 10-15 ingests, or weekly. Ask before auto-fixing anything. Output a lint report to `wiki/meta/lint-report-YYYY-MM-DD.md`.

---

## Dispatch as a Subagent

A lint pass reads dozens of wiki pages (frontmatter checks, link resolution, orphan detection). Doing this in the main thread bloats the conversation context with file contents that aren't useful after the report is written.

**Default behavior**: dispatch the work to the `wiki-lint-subagent` (defined in `agents/wiki-lint-subagent.md`). The subagent reads the entire vault in its own context and returns only the lint report — typically a few hundred tokens vs. tens of thousands.

```
Agent tool call:
  subagent_type: "wiki-lint-subagent"
  description: "Wiki health check"
  prompt: "Run a full lint pass over the vault at <vault_path>. Scope: <full | folder>. Return the structured lint report as defined in agents/wiki-lint-subagent.md."
```

After the subagent returns:
1. Save the report to `wiki/meta/lint-report-YYYY-MM-DD.md` (the caller / main thread does the file write, not the subagent)
2. Run the **graph-layer lint** in the main thread (it's a Python script call — see below — and produces small structured output)
3. Append the graph-layer output verbatim under a `## Graph Layer` heading in the report
4. Show the user a 5-line summary and ask: "Should I fix these automatically, or do you want to review each one?"

**When to skip the subagent and run inline**:
- Vault has fewer than 20 pages (overhead not worth it)
- User explicitly asks for an interactive lint (subagents can't ask questions mid-run)
- Scope is a single folder under 10 files

---

## Lint Checks

Work through these in order:

### Narrative wiki layer

1. **Orphan pages**. Wiki pages with no inbound wikilinks. They exist but nothing points to them.
2. **Dead links**. Wikilinks that reference a page that does not exist. When the target was renamed or folded into another page (a deleted `_run` ledger is the common case), the fix is a relink, not a stub: `skills/wiki/scripts/relink.py --from "<old>" --to "<new>" --vault wiki` (dry run by default; `--apply` writes; logs and lint reports are left as history).
3. **Stale claims**. Assertions on older pages that newer sources have contradicted or updated.
4. **Missing pages**. Concepts or entities mentioned in multiple pages but lacking their own page.
5. **Missing cross-references**. Entities mentioned in a page but not linked.
6. **Frontmatter gaps**. Pages missing required fields (type, status, created, updated, tags). `type` is also the one field the Open Knowledge Format requires — a page without it degrades the OKF export (`skills/wiki/scripts/okf_export.py` falls back to a folder-derived type). Missing `description` is INFO-level: the export derives one from the first paragraph, but an authored line exports better.
6a. **Decision records without a decider (WARN, Mode ADLC and Mode C).** A page in `decisions/` (or an ADR in a code wiki's `adrs/`) with no `decided_by` or no `evidence` (`skills/wiki/references/frontmatter.md` § decision). A decision page whose body is a team or tool choice (a branching rule, "we use X") is a WARN too: it belongs in the vault `AGENTS.md` (`skills/wiki/references/records.md`), and the fix is to move the line there and delete the page with a changelog row.
6b. **Work-record gaps (WARN, Mode ADLC).** A `user-stories/` page without `kind`, `epic` or `status`; a story `status: done` with no `done` date; an `epics/` page without `release`; a `releases/` page whose `epics` list names an epic that does not link back. Then `python3 <plugin>/skills/wiki/scripts/board.py --vault . --check`: exit 1 means `wiki/board.md` is stale against the stories; fix by running the script without `--check`.
7. **Empty sections**. Headings with no content underneath.
8. **Stale index entries**. Items in `wiki/index.md` pointing to renamed or deleted pages.
8a. **Stale `index.json`** (only if `wiki/index.json` exists). The generated locator's `generated` stamp predates the newest page under `wiki/` (or the code wikis, `services/*/wiki/` or `service-wikis/*/`, when built with `--services`): re-run `skills/wiki-query/scripts/build_index_json.py`. Same rule for cached sub-answer pages in `questions/` (frontmatter `scope:`) whose cited pages are newer.
6d. **The plugin's section in AGENTS.md (WARN).** `python3 <plugin>/skills/wiki/scripts/toolset.py --vault . wiki-block --check` exits 1 when the vault `AGENTS.md` has no `## Working with the wiki` section between the plugin's markers, or when the section no longer matches the `Toolset:` block. The fix is `wiki-block --write`, never a hand edit inside the markers. In a Mode ADLC vault run it for each service too (`wiki-block <service> --check`), and report a service with no `.agents/rules/code-navigation.md` while `code-nav` names `semble`, `serena` or `idea` (`/project-profile tools <service>`).
6c. **Roll-ups that drifted from the records (WARN, Mode ADLC).** Run `python3 <plugin>/skills/wiki/scripts/records_check.py --vault .` and paste its output: a run-ledger marker that disagrees with the story's `status` (the story page wins), a ledger line that says what a story waits for (that text belongs on the story page), and a work item named in a ledger, mission control, `hot.md` or a recent log entry that has no page.
8b. **History in page bodies (WARN).** Run `python3 <plugin>/skills/wiki/scripts/page_history_check.py --vault .` and paste its output. A `history` hit is a dated "Update" / "Correction" / "Revision" block, an "as filed" marker, a "superseded by" sentence, a "(was …)" or a struck-out value inside a page: pages hold the current state only (`skills/wiki/references/writing-style.md` § Pages that stay current). Fix: rewrite the passage as current content and move the fact of the change to the folder's `_changelog.md`. A hit inside a quoted operator sentence or a page about history itself is reported and left.
8c. **Changelog drift (WARN).** From the same run: `changelog-missing` (a folder with authored pages and no `_changelog.md`), `changelog-unlinked` (the folder's `_index.md` does not link it, or the folder has no `_index.md`), `changelog-stale` (its `updated:` is older than its newest row). Fix: create the file from the scaffold's shape, link it, bump the date.
8d. **Glossary drift (WARN).** `python3 <plugin>/skills/wiki/scripts/glossary.py --vault . build --check` exits 1 when a register changed and the glossary was not rebuilt; `… link` (dry run) lists first mentions not yet linked; every `id-clash` line (two pages whose filenames start with the same id) is a WARN naming the pages, and an unresolved one (exit 1, the id is not linked) says to rename the work pages (`references/glossary.md` § When two pages start with the same id); a `[[glossary#X]]` anchor with no `### X` heading on the page is a dead link (check 2). Fix: `build`, then `link --apply`. A vault with no `wiki/glossary.md` gets one INFO line pointing at `skills/wiki/references/glossary.md`.

### ADLC / multi-wiki layer (only if Mode ADLC)

9. **Broken traceability**. `requirements/` IDs with no `traces_to` link down to `user-stories/`, or stories with no `test-cases/` coverage. The chain requirement → story → test should hold.
10. **Orphan artifacts**. A `features/` page with no link to its service's architecture artifacts (`architecture-drivers.md`, `domain-model.md`, `adrs/`, `engineering-workflow.md`) under `services/*/wiki/` (or `service-wikis/*/` under `layout: worktrees`), an artifact not referenced from any `features/` page, or a page still named after a gate (`GATE-N-*.md`), which the 1.3.0 migration renames (`skills/wiki/references/migration-1.3.md`).
11. **Cross-wiki drift**. A feature marked shipped in the product wiki whose service code wiki shows no corresponding spec or decision — suggest running `wrap-up` to resync.
12. **Unstable IDs**. `req_id` / story / test IDs that were renumbered. They must be append-only and stable (ba-suite convention).
12a. **Feature back-link drift**. Check the `story ↔ feature` chain in **both** directions: every `user-stories/` page that claims a feature (`feature:` frontmatter or a `[[feature]]` link) must be named in that feature's note (stories list / traceability table), and every story a feature note names must claim it back. Measured in one production vault: 85 of 126 story pages (67%) were unnamed in their own feature's note and 10 of 12 feature notes were stale — the two current notes were current only because exactly one story claimed each. An unchecked invariant does not decay gradually; it decays completely and invisibly.
12b. **Stale denominators**. Any percentage or `N/M` total on a rollup page (readiness dashboards, `coverage/_index.md`, `meta/mission-control.md`, `meta/ba-activity.md`, feature notes) whose denominator no longer matches the register it summarises — `106/106 (100%)` against a register that has grown to 108 rows; a staleness marker naming 14 absent rows when 17 are absent. Re-derive both numbers from the source folder (grep, never increment) and report the denominator beside the ratio in the lint report; a percentage with a stale denominator reads as complete.
12c. **Ambiguous record names**. Two or more pages sharing a basename across folders (ten per-story evidence folders each holding `census.md`). `[[name]]` resolves to one of them arbitrarily, so every link meant for the others silently points at the wrong record. Rename with the story / feature identifier and rewrite the inbound links; workers are told to read two siblings before naming a file (see `technical-planning.md` § dispatcher rules).

### Graph layer (only if the toolset names graphify and `graphify-out/graph.json` exists)

The vault's `Toolset:` block decides (`code-nav`; `skills/wiki/references/toolset.md`): with Semble or Serena there is no graph to lint, so skip this layer and say so in one line of the report. Otherwise run the dedicated graph-lint helper. It cross-references `graph.json`, `labels.json`, and `wiki/code/_COMMUNITY_*.md` for consistency:

```bash
PYTHON=$(cat graphify-out/.graphify_python 2>/dev/null || echo python3)
# Resolve the skill directory across hosts. Honor CLAUDE_PLUGIN_ROOT when Claude Code
# sets it; otherwise check the common install paths for Claude Code, Codex, OpenCode,
# and Cursor.
SKILL_DIR=""
for cand in \
    "${CLAUDE_PLUGIN_ROOT:+$CLAUDE_PLUGIN_ROOT/skills/wiki-lint}" \
    "$HOME/.claude/plugins/adlc/skills/wiki-lint" \
    "$HOME/.codex/skills/adlc/skills/wiki-lint" \
    "$HOME/.opencode/skills/adlc/skills/wiki-lint" \
    "$HOME/.cursor/skills/adlc/skills/wiki-lint"; do
    [ -n "$cand" ] && [ -d "$cand" ] && { SKILL_DIR="$cand"; break; }
done
[ -z "$SKILL_DIR" ] && { echo "Cannot locate wiki-lint skill dir; set SKILL_DIR explicitly."; exit 1; }
$PYTHON "$SKILL_DIR/scripts/lint_graph.py" .
```

The helper checks:

9. **Title vs label mismatch (FAIL)**: a community page's frontmatter title disagrees with `labels.json`. Indicates labels.json corruption — re-run `/graphify-ingest` to recompute, or manually pick the correct label.
10. **Filename slug drift (WARN)**: `_COMMUNITY_NN_<slug>.md` slug doesn't match a slugification of the title. The page was renamed in one place but not the other.
11. **Cluster ID mismatch (FAIL)**: filename says cluster N, frontmatter says cluster M. Almost always a copy-paste mistake during manual edits.
12. **Member count drift (WARN)**: frontmatter `member_count` doesn't match actual cluster size in graph.json. Run `/graphify-update` and `regenerate.py` to refresh.
13. **Orphan community pages (FAIL)**: `_COMMUNITY_*.md` for a cluster ID no longer in `graph.json`. Delete the page or re-run `/graphify-update`.
14. **Missing labels (WARN)**: meaningful cluster (≥3 members) in graph.json without a `labels.json` entry. Run `/graphify-update` so the assistant can label it.
15. **Stale labels (WARN)**: `labels.json` entry for a cluster ID no longer in `graph.json`. Either remove manually or re-run `/graphify-update`.
16. **Missing community pages (WARN)**: meaningful cluster has no `_COMMUNITY_*.md` page. Run `regenerate.py` from the graphify-ingest skill.
17. **Graph staleness (INFO)**: source files modified after `graph.json` was last written. Suggests running `/graphify-update`.

The helper exits non-zero if any FAIL is present. Show its output verbatim in the lint report — don't paraphrase.

---

## Lint Report Format

Create at `wiki/meta/lint-report-YYYY-MM-DD.md`:

```markdown
---
type: meta
title: "Lint Report YYYY-MM-DD"
created: YYYY-MM-DD
updated: YYYY-MM-DD
tags: [meta, lint]
status: developing
---

# Lint Report: YYYY-MM-DD

## Summary
- Pages scanned: N
- Issues found: N
- Auto-fixed: N
- Needs review: N

## Orphan Pages
- [[Page Name]]: no inbound links. Suggest: link from [[Related Page]] or delete.

## Dead Links
- [[Missing Page]]: referenced in [[Source Page]] but does not exist. Suggest: create stub or remove link.

## Missing Pages
- "concept name": mentioned in [[Page A]], [[Page B]], [[Page C]]. Suggest: create a concept page.

## Frontmatter Gaps
- [[Page Name]]: missing fields: status, tags

## Stale Claims
- [[Page Name]]: claim "X" may conflict with newer source [[Newer Source]].

## Cross-Reference Gaps
- [[Entity Name]] mentioned in [[Page A]] without a wikilink.

## History in Pages
<paste the output of page_history_check.py; one line per hit, with the fix: rewrite and add a changelog row, or create / link the changelog>

## Glossary
- build --check: in step | DRIFT (run build)
- link dry run: N first mentions in M pages (run link --apply)
- dead glossary anchors: [[glossary#X]] in [[Page A]]

## Graph Layer (if applicable)
<paste the verbatim output of scripts/lint_graph.py here>
```

---

## Naming Conventions

Enforce these during lint:

| Element | Convention | Example |
|---------|-----------|---------|
| Filenames | Title Case with spaces | `Machine Learning.md` |
| Folders | lowercase with dashes | `wiki/data-models/` |
| Tags | lowercase, hierarchical | `#domain/architecture` |
| Wikilinks | match filename exactly | `[[Machine Learning]]` |

Filenames must be unique across the vault. Wikilinks work without paths only if filenames are unique.

---

## Writing Style Check

Run the AI-tells checker on the product wiki and every code wiki, and paste the `fix` findings with their file and line:

```bash
python3 <plugin>/skills/technical-writer/scripts/tells_check.py --fix-only wiki/ service-wikis/
```

(Name `services/<svc>/wiki/` instead of `service-wikis/` under `layout: symlinks`.) A `fix` finding is a WARN; the fix is the technical-writer skill's § The AI-tells pass. Report the `review` count without listing each one.

Also flag pages that violate the style guide:

- Not declarative present tense ("X basically does Y" instead of "X does Y")
- Missing source citations where claims are made
- Uncertainty not flagged with `> [!gap]`
- Contradictions not flagged with `> [!contradiction]`

---

## Dashboard

With `reader: obsidian` in the vault's `Toolset:` block (or no block), create or update `wiki/meta/dashboard.md` with these Dataview queries (they render with Obsidian's Dataview plugin):

````markdown
---
type: meta
title: "Dashboard"
updated: YYYY-MM-DD
---
# Wiki Dashboard

## Recent Activity
```dataview
TABLE type, status, updated FROM "wiki" SORT updated DESC LIMIT 15
```

## Seed Pages (Need Development)
```dataview
LIST FROM "wiki" WHERE status = "seed" SORT updated ASC
```

## Entities Missing Sources
```dataview
LIST FROM "wiki/entities" WHERE !sources OR length(sources) = 0
```

## Open Questions
```dataview
LIST FROM "wiki/questions" WHERE answer_quality = "draft" SORT created DESC
```
````

With `reader: wiki-renderer` or `none`, write the same four sections into `wiki/meta/dashboard.md` as plain Markdown tables computed from the frontmatter during this lint run (recent activity, seed pages, entities missing sources, open questions), with the run date in the lead-in: a Dataview block outside Obsidian renders as an empty code fence.

---

## Canvas Map (`reader: obsidian` only)

With `reader: obsidian`, create or update `wiki/meta/overview.canvas` for a visual domain map. Other readers do not render `.canvas` files; skip this section for them.

```json
{
  "nodes": [
    {
      "id": "1",
      "type": "file",
      "file": "wiki/overview.md",
      "x": 0, "y": 0,
      "width": 300, "height": 140,
      "color": "1"
    }
  ],
  "edges": []
}
```

Add one node per domain page. Connect domains that have significant cross-references. Colors map to the CSS scheme: 1=blue, 2=purple, 3=yellow, 4=orange, 5=green, 6=red.

---

## Before Auto-Fixing

Always show the lint report first. Ask: "Should I fix these automatically, or do you want to review each one?"

Safe to auto-fix:
- Adding missing frontmatter fields with placeholder values
- Creating stub pages for missing entities
- Adding wikilinks for unlinked mentions

Needs review before fixing:
- Deleting orphan pages (they might be intentionally isolated)
- Resolving contradictions (requires human judgment)
- Merging duplicate pages
