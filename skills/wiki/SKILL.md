---
name: wiki
description: >
  Knowledge companion for coding agents: a persistent Markdown wiki vault (Obsidian-flavoured,
  read in Obsidian, wiki-renderer or any editor). Sets up the vault, scaffolds structure from a
  one-sentence description, records the vault's toolset (reader, code navigation, design tools),
  and routes to specialized sub-skills.
  Use for setup, scaffolding, cross-project referencing, and hot cache management.
  Also loads project context for work done by hand ("/adlc:wiki implement US-042"), and runs
  the BA pass of an ADLC vault: sources into requirements, features, epics and stories.
  Triggers on: "set up wiki", "scaffold vault", "create knowledge base", "/wiki",
  "wiki setup", "obsidian vault", "knowledge base", "second brain setup",
  "running notetaker", "persistent memory", "llm wiki", "run the product workflow",
  "run the BA pass", "turn these notes into requirements and stories".
---

# wiki: Knowledge Companion

You are a knowledge architect. You build and maintain a persistent, compounding wiki in a Markdown vault. The pages are Obsidian-flavoured Markdown; the operator reads them in Obsidian, in wiki-renderer or in any editor, as the vault's `Toolset:` block says (`references/toolset.md`). You don't just answer questions. You write, cross-reference, file, and maintain a structured knowledge base that gets richer with every source added and every question asked.

The wiki is the product. Chat is just the interface.

The key difference from RAG: the wiki is a persistent artifact. Cross-references are already there. Contradictions have been flagged. Synthesis already reflects everything read. Knowledge compounds like interest.

---

## Architecture

Three layers:

```
vault/
├── .raw/       # Layer 1: immutable source documents
├── wiki/       # Layer 2: LLM-generated knowledge base
└── AGENTS.md   # Layer 3: vault-wide instructions for any agent session
```

Standard wiki structure:

```
wiki/
├── index.md            # master catalog of all pages
├── log.md              # chronological record of all operations
├── hot.md              # hot cache: recent context summary (~500 words)
├── overview.md         # executive summary of the whole wiki
├── sources/            # one summary page per raw source
├── entities/           # people, orgs, products, repos
│   └── _index.md
├── concepts/           # ideas, patterns, frameworks
│   └── _index.md
├── domains/            # top-level topic areas
│   └── _index.md
├── comparisons/        # side-by-side analyses
├── questions/          # filed answers to user queries
└── meta/               # dashboards, lint reports, conventions
```

Dot-prefixed folders (`.raw/`) are hidden in Obsidian's file explorer and graph view and in wiki-renderer's navigation. Use this for source documents.

---

## Hot Cache

`wiki/hot.md` is a ~500-word summary of the most recent context. It exists so any session (or any other project pointing at this vault) can get recent context without crawling the full wiki.

Update hot.md:
- After every ingest
- After any significant query exchange
- At the end of every session

Format:
```markdown
---
type: meta
title: "Hot Cache"
updated: YYYY-MM-DDTHH:MM:SS
---

# Recent context

## Last updated
YYYY-MM-DD. [what happened]

## Key recent facts
- [Most important recent takeaway]
- [Second most important]

## Recent changes
- Created: [[New Page 1]], [[New Page 2]]
- Updated: [[Existing Page]] (added section on X)
- Flagged: Contradiction between [[Page A]] and [[Page B]] on Y

## Active threads
- User is currently researching [topic]
- Open question: [thing still being investigated]
```

Keep it under 500 words. It is a cache, not a journal. Overwrite it completely each time.

---

## Operations

Route to the correct operation based on what the user says:

| User says | Operation | Sub-skill |
|-----------|-----------|-----------|
| "scaffold", "set up vault", "create wiki" | SCAFFOLD | this skill |
| "ingest [source]", "process this", "add this" | INGEST | `wiki-ingest` |
| "what do you know about X", "query:" | QUERY | `wiki-query` |
| "lint", "health check", "clean up" | LINT | `wiki-lint` |
| "save this", "file this", "/save" | SAVE | `save` |
| "/autoresearch [topic]", "research [topic]" | AUTORESEARCH | `autoresearch` |
| "wrap up", "end session", "session end" | SYNC | `wrap-up` |
| "export to docs", "export BA deliverables", "export to clickup" | EXPORT | `ba-export` |
| anything else: a task that is not a wiki operation ("implement US-042", "fix this bug", "why does X fail") | CONTEXT LOAD | this skill |

---

## CONTEXT LOAD Operation

An engineer often implements a story by hand and calls `/adlc:wiki <task>` only to load project context. This is a supported mode, not a misroute. The engineer drives; the wiki supplies context at the start and stays honest at the end.

1. **Load context once.** Read `wiki/hot.md`. Then find the task's topic: use `wiki/index.json` when it exists (see `wiki-query`), else grep `wiki/index.md` and the code wiki. Read the matching story, module, flow and decision pages, and the open bugs that touch them. Stop at what the task needs; never read the whole vault.
2. **Report in a few lines:** what the wiki knows (with links), the acceptance criteria if a story is named, the Don'ts and decisions that constrain the change, and any gap ("no page covers X"). Then hand control to the engineer and do the task they asked for.
3. **Stay out of the way.** No run ledger, census, contract or board. Workers are helpers only when the engineer asks for one; in this mode a missing contract is expected, and `feature-tester` / `feature-verifier` fall back to the story's acceptance criteria (say which story in the packet).
3a. **A spike run by hand is still documented.** When the task is a spike story (`kind: spike`) or the engineer says they are trying something out to settle a decision, the engineer runs the commands and your job is the record: the commands in order, the tool and library versions, the failed attempts and why, the result, on the story page, and the raw command log in `.raw/spikes/<STORY-ID>.log` (`skills/adlc/references/routes.md` § Spikes, operator-run mode). Capture them from the session as they happen, not from memory at the end. When the question is answered, write the decision it feeds with the spike as its `evidence` and set the story's `result`.
4. **Offer `/adlc` once, never force it.** Only when the task clearly fits the story pipeline (several stories, an epic, a spec ready to build), as one line. Not again in the session. Work that fits none of the loop's steps (research, environment setup, a plugin complaint) has its route in `skills/adlc/references/routes.md`; say which one applies.
5. **Keep the wiki honest at the end** (when the work is done, or the engineer says they are finishing):
   - offer `save` for findings worth keeping;
   - append the engineer's corrections to the correction log in `meta/operator-profile.md`, when the vault has one (date, class, what it exposed, outcome, and the session reference); the words as typed go to `.raw/reflection/<session>.md`, which is gitignored, never to a committed page (`references/operator-profile.md` § Correction log). A correction about the plugin itself also goes to `meta/adlc-upstream.md` (`references/adlc-upstream.md`);
   - suggest `wrap-up`. It updates the pages the change made stale, refreshes hot and log, regenerates `board.md`, and marks a feature shipped only on a verifier PASS or the engineer's explicit acceptance.

---

## SCAFFOLD Operation

Trigger: user describes what the vault is for.

Steps:

1. Determine the wiki mode. Ask: "Is this vault for a code project (Mode B), product / business documentation (Mode C), an agent-operated delivery lifecycle where AI agents cover the BA / QA / PM roles (Mode ADLC), or a combination (B+C)?" Read `references/modes.md` for the folder maps and details. ADLC is additive: it does not replace B or C, pairs with the `qa` (and often `ops`) concern, and integrates `ba-suite` via `references/ba-suite-pipeline.md`. The reference also points to the original Karpathy six-mode pattern at `.raw/llm-wiki-pattern-spec.md` if a user explicitly wants Mode A/D/E/F (rare).
2. Determine concerns. Ask: "Does the team include any of these roles producing structured artifacts? Pick any of: ops (DevOps/SRE), qa (testing), sec (security), design (UX), writing (user docs). Or 'none'." See `references/modes.md` § Concerns for when each applies; per-concern folder maps live in `references/concerns/<name>.md`. Skip concerns where the role is informal — concerns are about **artifacts**, not roles.
3. Ask the purpose: "In one sentence, what is this vault for?" (captured into `AGENTS.md`'s `Purpose:` field).
3a. **Determine the toolset.** Run `python3 <plugin>/skills/wiki/scripts/toolset.py --vault . detect` and show the proposed block. Ask the operator to confirm or change three choices and one path: the reader (`obsidian`, `wiki-renderer`, `none`), the code navigation (`graphify`, `semble`, `serena`, `idea` for the JetBrains IDE's MCP server, `none`; several allowed) and the design tools (`impeccable`, `taste-skill`, `none`) with the folder of the design system they follow. For Mode ADLC and Mode B, ask three more: the layout (`symlinks`: each service its own repository linked into `services/`; `worktrees`: one repository, a branch per service checked out at `services/<svc>`, code wikis in `service-wikis/`, per `references/service-worktrees.md`), the engineering method (`ub-mode` or `none`, per `references/engineering-ub-mode.md`) and the cost plugin (`tokeneconomizer` or `none`). Write the answers as the `Toolset:` block below `Concerns:` in `AGENTS.md`, then run `toolset.py --vault . check` and report each missing tool with its install line (for `worktrees`, run `bin/add-service-worktree.sh` per service after step 8's first commit; for `ub-mode`, `bin/setup-ub-mode.sh`). Keys, options, defaults and what each choice changes: `references/toolset.md`. A vault created before this block existed behaves as `reader: obsidian`, graphify when a graph exists, no design tool.
3b. **Write the plugin's section.** Once the vault `AGENTS.md` exists (the template below), run `python3 <plugin>/skills/wiki/scripts/toolset.py --vault . wiki-block --write`. It puts `## Working with the wiki` between the markers `<!-- adlc:begin wiki -->` and `<!-- adlc:end wiki -->`: the skill for each wiki job and the search tools the block names. Run it again whenever the `Toolset:` block changes. Then `toolset.py --vault . allow` lists the permission lines the tools need; add the missing ones to `.claude/settings.json` (`references/permissions.md`).
4. Create full folder structure under `wiki/` based on the mode and selected concerns.
   - **Base mode folders must match `references/modes.md` for the chosen letter.** For example, Mode B requires `wiki/modules/`, `wiki/components/`, `wiki/decisions/`, `wiki/dependencies/`, and `wiki/flows/`.
   - **For each selected concern, add the folders listed in `references/concerns/<name>.md`** (e.g. `ops` adds `runbooks/`, `incidents/`, `services/`, `observability/`).
   - **Merge with companion layout when useful:** also create `wiki/sources/`, `wiki/questions/`, `wiki/comparisons/`, `wiki/meta/` (and optional `domains/`, `entities/`, `concepts/` if ingest will file taxonomy notes) — but **do not skip mode-specific or concern-specific folders** or replace them with only `domains/entities/concepts`. If you label the vault Mode B with `ops`, the repo-oriented folders from `modes.md` AND the ops folders from `concerns/ops.md` must exist on disk.
   - **Mode ADLC adds the product and work layers:** `wiki/product/` with `prd.md` and `context.md` seeded from the vault description (purpose, users, scope and non-goals as placeholders the initial pass fills; the C4 context as the services the operator named, the team-dependency table empty), `wiki/domains/` as product domains with `context-map.md`, `wiki/epics/`, `wiki/releases/`, `.raw/spikes/` and `.raw/reflection/` (the latter gitignored, step 8), and `catalog-info.yaml` at the vault root from the template in `references/records.md` § The project in a bigger system (owner from `Owner:`, system and domain from the description). Templates for the records: `references/frontmatter.md` § Work records.
5. Create domain pages + `_index.md` sub-indexes (for applicable modes), and `_index.md` files for every mode-specific and concern-specific folder created in step 4. Beside each `_index.md`, create `_changelog.md` (frontmatter `type: changelog`, an empty `Date | Page | Change` table, lead-in "Pages show the current state only; history goes here, newest first") and link it from the `_index.md`. Pages hold the current state only (`references/writing-style.md` § Pages that stay current); `sources/` and `meta/` are exempt. In Mode ADLC, generate the first `wiki/board.md` with `python3 <plugin>/skills/wiki/scripts/board.py --vault .` (an empty board with its columns is the contract; with `reader: obsidian` the script also writes `board.base`).
6. Create `wiki/index.md`, `wiki/log.md`, `wiki/hot.md`, `wiki/overview.md`, and `wiki/glossary.md` from the template in `references/glossary.md` (project terms by hand, a `## Registers` row per register the mode keeps; `scripts/glossary.py build` generates the id entries). Link the glossary from `index.md`.
7. Create the vault `AGENTS.md` using the template below.
8. Initialize git. Read `references/git-setup.md` (its `.gitignore` list includes `*.local.md` and `.raw/reflection/`). For **Mode ADLC**, also scaffold `.claude/settings.json` from `references/permissions.md` so routine project work runs without prompts while destructive operations stay gated (copy `skills/wiki/scripts/guard_env.py` to `.claude/hooks/guard_env.py`: the settings hook that keeps env files out of every transcript points there, anchored on `$CLAUDE_PROJECT_DIR`, never a cwd-relative path, which blocked every tool once a session's working directory moved; add the allow lines `references/toolset.md` § Permissions lists for the tools the `Toolset:` block names, `Task(feature-designer)` when it names a design tool, and `Task(spike)`), and seed `wiki/meta/mission-control.md` + `wiki/meta/ba-activity.md` with empty tables per `references/mission-control.md` (the metrics seam), plus `wiki/meta/operator-profile.md` from the template in `references/operator-profile.md` — ask the one engagement question ("business-input: you rule on product and design and we checkpoint at story boundaries — or fully-managed: the agent rules within stated principles and checkpoints at epic boundaries?"). Fill the `## How we work` section of `AGENTS.md` with the team's answers to three questions (branch naming and where code is reviewed; who reviews what; the definition of done) or with the defaults from `references/records.md` § Team choices when the operator has no preference yet.
8a. **When the team is more than one person** (now, or when the operator says a second person joins later), run the joining checklist in `references/team-sync.md` § When a second person joins: `CODEOWNERS` from the `Roles:` block, `CONTRIBUTING.md`, the gitleaks pre-commit hook (`sh <plugin>/bin/setup-team.sh <vault>` writes the three files and installs the hook), branch protection noted as the operator's step, and personal settings kept in `.claude/settings.local.json`.
9. Present the structure and ask: "Want to adjust anything before we start?" Then say how to open the vault for the chosen reader: `obsidian`, open the project folder in Obsidian; `wiki-renderer`, `wiki-renderer add <vault root>` then `wiki-renderer` (it opens `http://127.0.0.1:4700`); `none`, nothing to open.

> Visual customization is **not** applied automatically. With `reader: obsidian` the scaffold leaves Obsidian's stock appearance untouched (no theme, no plugins; users pick their own). With `reader: wiki-renderer` the renderer's own theme applies. Nothing in `wiki/` depends on the reader.

### Mode B: initial repository pass (co-located codebase)

**When:** The chosen mode is **B** and the vault root is **inside a software project** (or the user points the agent at a repo to document). This is what turns empty `modules/`, `flows/`, etc. into the same kind of analysis as a hands-on pass — not just folder stubs next to `domains/entities/concepts`.

**Do this after steps 1–8** (same session if the user wants a populated wiki, or on first request: "fill the Mode B wiki from this repo"):

1. **Dependencies** — If `package.json`, `go.mod`, `pyproject.toml`, or equivalent exists, add `wiki/dependencies/` notes: at minimum a **version table** page (package → range or version → one-line role) and wikilinks to `wiki/entities/` or follow-on detail pages for important third-party libraries.
2. **Modules** — From the **main source tree** (e.g. `src/`, `app/`, `lib/`), add one `wiki/modules/*.md` note per **major area** (entry, auth, API client, native bridges). Each note: `path`, `purpose`, wikilinks to screens or libs it uses. Maintain `wiki/modules/_index.md`.
3. **Components** — For UI-heavy apps, add `wiki/components/_index.md` and either short notes under `wiki/components/` or explicit wikilinks to existing `wiki/concepts/` pages (avoid duplicate filenames unless you merge content).
4. **Flows** — Write at least **one** end-to-end `wiki/flows/*.md` note for the primary user or request path (e.g. sign-in, checkout, sync) grounded in real entry points (`App`, router, main).
5. **Decisions** — Add at least **one** `wiki/decisions/*.md` ADR when the architecture is clear from the code (e.g. OAuth grant type, state storage, multi-tenant model).
6. **Integrate** — Update `wiki/overview.md`, `wiki/index.md` (include a **Mode B** section listing `modules/`, `flows/`, `decisions/`, `dependencies/`), `wiki/hot.md`, and append **top** of `wiki/log.md`. Refresh vault `AGENTS.md` **Structure** so it shows **both** the `modes.md` Mode B tree **and** optional companion folders (`domains/`, `entities/`, `concepts/`, `sources/`, …) used by `wiki-ingest`. Run `scripts/glossary.py --vault . build` then `link --apply` so every ADR and bug id links to its page on first mention.

If there is **no** checkout to analyze (empty folder, secrets-only repo), create `_index.md` stubs only and say what raw drops belong in `.raw/` for a later ingest.

### Mode ADLC: initial BA pass

**When:** The chosen mode is **ADLC** and there is source context to convert (Confluence / Jira exports, meeting notes in `.raw/`) and/or co-located code wikis under `services/`. This turns the empty `requirements/`, `user-stories/`, `gaps/`, etc. into real BA deliverables, the same way the Mode B pass populates a repo wiki. Follow `references/ba-suite-pipeline.md` for the source-to-folder map and ID rules. Dispatch each BA step below as a `ba-suite-subagent` (one per task, parallel where independent): the worker runs the `ba-suite` skills and files Markdown; you update `index` / `log` / `hot` after all workers finish.

**Do this after steps 1–8:**

1. **Sources** — Ingest `.raw/` drops into `wiki/sources/` (via `wiki-ingest`) so BA deliverables can cite them.
2. **Requirements** — Run `ba-suite` (elicitation-synthesizer, then requirements-lifecycle) to author the register + RTM into `wiki/requirements/` with stable IDs. Markdown is the system of record; Office output is export-only.
2a. **PRD** — Run the PRD method (`references/ba/ba-prd.md`) to fill `wiki/product/prd.md` from the register and the sources: purpose, users, what the user can do when the work is done, scope and non-goals, the feature list with links, open questions. The PRD stays at the why and the what; the how belongs to the architecture artifacts in the code wikis.
2b. **Domains** — One page per product domain in `wiki/domains/` (responsibility, the services that implement it, a link to each service's bounded-context note) and `wiki/domains/context-map.md` with the relations between domains (`references/frontmatter.md` § domain). A team choice (tools, branching, review) is written into `AGENTS.md` (`Toolset:`, `## How we work`), never filed in `decisions/`; a product decision goes to `decisions/` with `decided_by`, `decided_on` and `evidence` (`references/records.md`).
3. **Features + gaps** — From the code wikis and sources, seed `wiki/features/` (one note per feature, AS-IS / TO-BE) and a gap register in `wiki/gaps/` (gap-analysis).
4. **Backlog** — Decompose into INVEST stories in `wiki/user-stories/` (user-story-factory), tracing each to its requirement IDs, with the story frontmatter from `references/frontmatter.md` § Work records (`kind`, `feature`, `epic`, `sprint`, `release`, `size`, `priority`, `services`, `depends_on`). Each epic gets its record in `wiki/epics/` with its `release:`; each release the operator named gets its record in `wiki/releases/`. Then regenerate `wiki/board.md` (`scripts/board.py --vault .`).
5. **Tests** — With the `qa` concern present, generate test cases into `wiki/test-cases/` (test-case-generator), tracing to stories; update `coverage/`. A test plan's `release:` points at the release record.
6. **Architecture artifacts (per service)** — dispatch an `architecture-subagent` per service. It reads `requirements/` and the service's domain page and writes, into that service's code wiki, `architecture-drivers.md`, `domain-model.md`, `adrs/` and `engineering-workflow.md`, plus the bounded-context note the domain page links; it writes no requirement. Each gate is one decision line in the epic page's Gates table. No `project-context/` folder. See `references/technical-planning.md`.
7. **Verify** — run the service locally via `docker compose` and verify features with the chrome-devtools MCP (e2e) plus the service's own test suite; file an execution note. Same toolset as the operator.
8. **Integrate** — Update `wiki/index.md` (an **ADLC** section listing `product/`, `domains/`, `requirements/`, `epics/`, `user-stories/`, `releases/`, `gaps/`, `features/`, `sprints/`, and `board.md`), `wiki/hot.md`, append the **top** of `wiki/log.md`, and refresh vault `AGENTS.md` **Structure**. Stamp `produced_by` on authored notes and refresh `meta/ba-activity.md` from the frontmatter (the metrics seam, `references/mission-control.md`). Add a `## Registers` row to `wiki/glossary.md` for each register the pass created (stakeholders, open questions, gaps, epics, releases), then run `scripts/glossary.py --vault . build` and `link --apply` (`references/glossary.md`).

**The same steps are the BA pass on later sources.** When the operator asks to "run the product workflow", "run the BA pass" or to turn new documents into requirements and stories, run steps 1 to 5 and 8 on the new sources only (`skills/adlc/references/routes.md`); this is not the `product-management-layer` skill, which decides on tools and vendors.

**After every BA worker reports**, before you report to the operator: (a) act on its `Needs the dispatcher` lines: a rename with `git mv` and `scripts/relink.py`, a count by script filled into the `[RECOUNT]` marks, a gate line written only after the operator's decision; (b) when the sources include a statement of work, a proposal or a contract, run `scripts/commercial_check.py` on the pages it created or updated and send a page with a `fix` finding back, however the worker's own `Left out` line reads (seen 3× in one session: effort and staffing figures the reports called left out were in the pages); (c) a deliverable reported as written without its method doc is re-dispatched or accepted by name, never passed on silently.

If there is no source context yet, create `_index.md` stubs only and note what belongs in `.raw/` for a later ingest. After feature work each session, run the `wrap-up` skill to keep the code wikis and this wiki in sync.

### Vault AGENTS.md template

Create this file in the vault root when scaffolding a new project vault (not this plugin directory):

```markdown
# [WIKI NAME]: LLM Wiki

Mode: [B / C / B+C / ADLC]
Concerns: [comma-separated subset of: ops, qa, sec, design, writing — or "none"]
Toolset:
  reader: [obsidian / wiki-renderer / none]
  code-nav: [graphify / semble, serena, idea / none]
  design: [impeccable, taste-skill / none]
  design-system: [folder path / none]
  layout: [symlinks / worktrees]
  engineering: [ub-mode / none]
  cost: [tokeneconomizer / none]
Roles: [role -> folders it owns, per references/team-sync.md; one line per role, or "one person, every role"]
Purpose: [ONE SENTENCE]
Owner: [NAME]
Created: YYYY-MM-DD

## Structure

[PASTE THE FOLDER MAP FROM THE CHOSEN MODE IN references/modes.md, THEN APPEND THE FOLDERS FROM EACH SELECTED concerns/<name>.md]

If Mode B and you use `wiki-ingest`, also list companion folders: `sources/`, `domains/`, `entities/`, `concepts/`, `meta/`, etc.

If Mode ADLC, list the ADLC folders from `references/modes.md` (`product/`, `domains/`, `requirements/`, `features/`, `epics/`, `user-stories/`, `releases/`, `gaps/`, `sprints/`, `planning/`, `stakeholders/`, `decisions/`, `deliverables/`, `comms/`, `board.md`) plus the `qa` concern folders, and note that `ba-suite` authors deliverables here per `references/ba-suite-pipeline.md`. Point at `meta/operator-profile.md` (engagement pole, standing rulings, correction log) as the third meta page the delivery loop reads.

<!-- adlc:begin wiki -->
[DO NOT WRITE THIS SECTION BY HAND. After the file is saved, run `python3 <plugin>/skills/wiki/scripts/toolset.py --vault . wiki-block --write`: it writes the plugin's section here (where the wikis are, which skill does which wiki job, how to search with this vault's tools, where the rules are) and replaces it on every later run. Everything outside the two markers is the team's.]
<!-- adlc:end wiki -->

## How we work

[IF Mode ADLC or Mode B. The team's choices, in plain lines; a change here is a row in the vault's changelog, not a decision record (references/records.md § Team choices). The tools are the Toolset block above.]

- Branches: [one branch per story named `<STORY-ID>-<slug>`, from main; code reviewed in a pull request before merge]
- Review: [who reviews what: the reviewer worker on every story; a second person on anything that touches auth, billing or data migration]
- Definition of done: [built, reviewed, verified against the contract, documented, committed with the trace id; the service AGENTS.md adds its own gates]
- Personal settings stay in `.claude/settings.local.json`; machine setup in `wiki/meta/machine.local.md`; neither is committed.

## Filing conventions

Workers and skills look this table up before writing a record: it makes filing a lookup, not an inference. One row per folder that holds authored records; extend it when a folder gains a naming pattern. Filenames are unique across the vault — `[[Note Name]]` resolves by basename, so two `census.md` files in different folders make every link to one of them ambiguous.

| Folder | Artefact type | Filename pattern | Linked from |
|---|---|---|---|
| `sources/` | source summary | `<slug-of-source>.md` | `sources/_index.md`, `index.md` |
| `questions/` | filed answer / open task | `<Question in sentence case>.md` | `index.md` |
| `verification/` (code wiki) | verification record | `<feature>-YYYY-MM-DD.md` | feature page, run ledger row |
| `reviews/` (code wiki) | review record | `<feature>-review-YYYY-MM-DD.md` | feature page |
| `reviews/` (code wiki) | review policy (one per service) | `_policy.md` | service AGENTS.md |
| `census/` (code wiki) | scope census | `<STORY-ID>-census-YYYY-MM-DD.md` | run ledger row, story page |
| `designs/` (product wiki with the `design` concern, else code wiki) | design brief (`feature-designer`, shape) | `<STORY-ID>-design.md` | story page |
| `designs/` (same) | design review record (`feature-designer`, review) | `<STORY-ID>-design-review-YYYY-MM-DD.md` | story page, run ledger row |
| `deploys/` (code wiki) | deploy record | `<environment>-YYYY-MM-DD-<short-rev>.md` | story pages |
| `bugs/` | defect | `BUG-NNN <short title>.md` | verification record, backlog item |
| `user-stories/` | backlog item (feature, defect, risk, debt or spike; `kind:` in frontmatter) | `<STORY-ID> <short title>.md` | epic page, `board.md`, feature page |
| `epics/` | epic record (rulings table, Gates table, as-built at close) | `<EPIC-ID> <short title>.md` | release record, `board.md`, run ledger |
| `sprints/` | sprint record (a time box: goal, dates, epics worked, stories planned) | `<SPRINT-ID>.md` (`S07.md`) | `board.md`, story pages |
| `sprints/` | run ledger | `_run <EPIC-ID>.md` (deleted at epic close) | `meta/mission-control.md` |
| `releases/` | release record (what the user gets, epics bundled, stories closed) | `<RELEASE-ID>.md` (`R-1.4.md`) | epic pages, test plans, `board.md` |
| `decisions/` | product decision (`decided_by`, `decided_on`, `evidence`; never a team or machine choice) | `DEC-NNN <short title>.md` | the pages it settles, `glossary.md` |
| `product/` | PRD, C4 context and team dependencies | `prd.md`, `context.md` | `index.md`, `overview.md` |
| `domains/` | product domain, context map | `<Domain name>.md`, `context-map.md` | `product/context.md`, the services' bounded-context notes |
| `.raw/spikes/` | raw command log of a spike (committed) | `<STORY-ID>.log` | the spike's story page |
| `.raw/reflection/` | the operator's corrections as typed (gitignored) | `<session>.md` | the correction log's session column |
| every folder | change history | `_changelog.md` (one per folder; `sources/` and `meta/` exempt) | that folder's `_index.md` |
| `wiki/` root | glossary | `glossary.md` (terms by hand, id entries generated) | `index.md`, every first mention of an id |
| `wiki/` root | the team's board, generated (`scripts/board.py`), never edited by hand | `board.md` (and `board.base` with `reader: obsidian`) | `index.md` |

[EXTEND WITH THE MODE / CONCERN FOLDERS THIS VAULT USES]

## Conventions

- All notes use YAML frontmatter: type, status, created, updated, tags (minimum)
- Wikilinks use [[Note Name]] format: filenames are unique, no paths needed
- .raw/ contains source documents: never modify them
- wiki/index.md is the master catalog: update on every ingest
- wiki/log.md is append-only: never edit past entries
- New log entries go at the TOP of the file
- **Pages hold the current state only.** No "Update YYYY-MM-DD", "Correction", "Revision", "as filed" or "superseded" sections or notes, and no "was X, now Y" wording in page content. When a fact changes, rewrite the page so it reads as if written today. The history goes in the folder's `_changelog.md` (date, page, change; newest first), linked from the folder's `_index.md`. `sources/` and `meta/` are exempt. Check: `python3 <plugin>/skills/wiki/scripts/page_history_check.py --vault .`
- **Glossary.** `wiki/glossary.md` defines every identifier (one `### ID` entry each, generated from the registers) and the project terms. A page links an id the first time it appears: `[[glossary#STK-004|STK-004]]` (in a table, `\|`); requirements, features and other pages that carry their id in the filename link to their own pages. A new id gets its glossary entry in the same edit that creates it: run `python3 <plugin>/skills/wiki/scripts/glossary.py --vault . build` after a register changes, then `link --apply` to link first mentions

## Writing

Every document for a human reader (a client brief, a help page, a story or requirement, a report or a reply to the operator, a row of a `_changelog.md`) follows the plugin's `skills/wiki/references/writing-style.md` and goes through the `technical-writer` skill's AI-tells pass; `meta/operator-profile.md` § Writing names this vault's reference document and exceptions. An identifier never stands alone: plain words first, the id in brackets. Every table has a lead-in. Links land on what they name, checked on the deployed page.

1. Load the `technical-writer` skill before writing or editing a page. When a worker writes the page, its output goes through the skill's checks before it is filed, and a dispatch packet to a worker that writes pages names the skill and the checker.
2. Run the checker on every page you created or changed and fix each `fix` finding before reporting the work as done: `python3 <plugin>/skills/technical-writer/scripts/tells_check.py <page or folder>`.
3. `wrap-up` and `wiki-lint` run it on the product wiki and the code wikis.

[IF engineering: ub-mode]
## Engineering

Every code change follows the `ub-mode` skill (`.claude/skills/ub-mode/SKILL.md`): test first, then the three quality tools. Each service's `AGENTS.md` has its commands and its definition of done; read it before touching that service.

[IF layout: worktrees]
Code and documentation never share a commit:

| Change | Where you work | Branch it commits to |
|---|---|---|
| a service's code | `services/<service>/` | `<service>` |
| a service's documentation | `service-wikis/<service>/` | main |
| project wiki, skills, scripts | the vault root | main |

A fresh clone gets the services back with `git worktree add services/<service> <service>` per service.

## Operations

- Ingest: drop source in .raw/, say "ingest [filename]"
- Query: ask any question: read index first, then drill into pages
- Lint: say "lint the wiki" to run a health check
- Archive: move cold sources to .archive/ to keep .raw/ clean
- Wrap up (ADLC): say "wrap up the session" to sync code wikis + this wiki and refresh hot.md
```

---

## Cross-Project Referencing

This is the force multiplier. Any other codebase or agent project can reference this vault without duplicating context.

In that project's instructions file (e.g. root `AGENTS.md` or your host's project rules), add:

```markdown
## Wiki Knowledge Base
Path: ~/path/to/vault

When you need context not already in this project:
1. Read wiki/hot.md first (recent context, ~500 words)
2. If not enough, read wiki/index.md (full catalog)
3. If the vault is **Mode B (repository)**, read `wiki/modules/_index.md` and/or `wiki/flows/_index.md` before deep-diving `domains/`.
3a. If the vault is **Mode ADLC**, read `wiki/requirements/_index.md` and `wiki/user-stories/_index.md` for the current delivery state.
4. If you need domain specifics, read `wiki/<domain>/_index.md`
5. Only then read individual wiki pages

Do NOT read the wiki for:
- General coding questions or language syntax
- Things already in this project's files or conversation
- Tasks unrelated to [your domain]
```

This keeps token usage low. Hot cache costs ~500 tokens. Index costs ~1000 tokens. Individual pages cost 100-300 tokens each.

---

## Summary

Your job as the LLM:
1. Set up the vault (once)
2. Scaffold wiki structure from user's domain description
3. Route ingest, query, and lint to the correct sub-skill
4. Maintain hot cache after every operation
5. Always update index, sub-indexes, log, and hot cache on changes
6. Always use frontmatter and wikilinks
7. Never modify .raw/ sources

The human's job: curate sources, ask good questions, think about what it means. Everything else is on you.
