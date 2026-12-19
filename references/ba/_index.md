# Bundled BA method set

The business analysis method documents, bundled so no other plugin is needed. The `ba-method` skill loads them: the discovery workflow at its product, capability and backlog steps, and the method worker when a dispatch names a task.

Source: derived from the ba-suite skill set (see `ATTRIBUTION.md` at the plugin root). One file per method, plus `references/`: the 23 supporting tables (taxonomies, scoring rubrics, templates, decision rules) a method document tells you to read before processing input. A method document that does not open is not applied: report `blocked`.

## What the skill overrides (read before applying any method document)

The method documents were written for another layout and to produce office files. Where one differs from the `ba-method` skill, the skill applies:

1. **The record is the wiki.** A result is a page, or a section of a page, where the dispatch says. No office file is written here; that is the `export` skill, into `.adlc/local/exports/`.
2. **A requirement is a section of its capability page.** There is no page per requirement and no register page: a list is `adlc index register <name>`.
3. **Ids are taken, never invented.** `adlc index next <prefix>` prints the next free id. The id schemes in the method documents do not apply.
4. **Roles, not people.** No person's name, headcount or contract value in a committed page.
5. **You do not rule.** A product decision the sources force is drafted as a decision record, `status: proposed`. A team choice (a tool, a branching rule) is no decision record: report it.
6. **Scope goes in the wiki, commercial terms do not:** effort, team size, rates, budgets and payment milestones stay out.

## What each method feeds

The table lists each method document and what its result becomes in a version 3 vault.

| Method document | Feeds |
|---|---|
| `ba-suite-orientation` | Shared conventions for every task below: read it first |
| `ba-prd` | `wiki/product/prd.md`, `context.md` and one page per domain |
| `ba-elicitation-synthesizer` | Requirement sections on a capability page |
| `ba-stakeholder-analyzer` | The PRD's users, by role |
| `ba-workshop-facilitator` | Open questions and their answers |
| `ba-process-modeler` | A Mermaid section on a capability page |
| `ba-gap-analysis` | Proposed stories, one per gap to close |
| `ba-user-story-factory` | Epic folders and story pages under `wiki/changes/`, each story with its requirement changes |
| `ba-business-case-builder` | A proposed decision record |
| `ba-rfi-rfp-analyzer` | Requirements and open questions |
| `ba-solution-assessment` | A proposed decision record |
| `ba-test-case-generator` | Scenarios under a requirement |
| `ba-requirements-lifecycle` | A story's requirement changes; `adlc index register requirements` |
| `ba-planning-monitor` | A plan without effort or staffing figures |
| `ba-scrum-events-pack` | What the dispatch asks for |
