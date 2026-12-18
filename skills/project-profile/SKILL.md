---
name: project-profile
description: >
  Build or refresh AGENTS.md and the project's rule files. Reviews what the project
  already has (context files, rule files, local workers, permission lines, MCP servers),
  extracts build/test/lint commands via the mechanical-scanner subagent, runs a short
  tribal-knowledge interview, writes one rule per file under .agents/rules/ so AGENTS.md
  stays short, and configures the tools the vault's toolset names for the flow and its
  subagents (the code-navigation rule, permission lines, local worker tool lists, the
  plugin's wiki section in AGENTS.md). Output is AGENTS.md-spec compatible, so it works
  across Codex, Cursor, Copilot, Aider, and Claude Code. Trigger phrases:
  /project-profile, /project-profile tools, set up agents.md, build project profile,
  init project context, create AGENTS.md, scan project conventions, brownfield setup,
  configure the tools for this project, add a project rule.
---

# project-profile: Build the Calibration Artifact

This skill creates `AGENTS.md` and the rule files in `.agents/rules/` for a project, and configures the tools the vault's toolset names so the delivery flow and its subagents can use them. The output is the **calibration layer** that helps coding agents — Claude Code, Codex, Cursor, Copilot, Aider, etc. — produce code that fits the host project's conventions.

The design is informed by the [[Project Profile Skill Suite]] and the empirical findings in [[evaluating-agents-md-eth]]. Key load-bearing constraints:

- **AGENTS.md auto-generated from configs is net-positive only when content is concrete.** Repository overviews are net-negative. Cut them.
- **Tribal knowledge is the only consistent positive.** Interview the human; don't guess.
- **Specific actionable directives outperform descriptive prose 1.6×** in agent compliance.
- **Cross-tool standard is AGENTS.md.** Don't invent a adlc-specific format.

## When to invoke

- A project has no `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, or `CONVENTIONS.md` and the user wants agent context set up.
- A brownfield repo where new code should match existing conventions.
- The user says "/project-profile", "set up AGENTS.md", "init project context", "scan project conventions".

Do NOT invoke for:
- Greenfield empty repos (no conventions exist yet — wait until there's something to capture).
- Pure docs-only repos (no build/test commands to extract).

## What goes where

`AGENTS.md` stays short: the commands (build, test, lint), the language version, the code generations, a pointer to the rules, and the one section the plugin owns. Everything else is a rule file.

| Content | Where | Who writes it |
|---|---|---|
| Build, test, lint commands; language version; code generations | `AGENTS.md`, the skill-owned sections | this skill, from the scan |
| A convention, a "never touch", a "use X not Y" | `.agents/rules/<slug>.md`, one rule per file, listed in `_index.md` | this skill, from the interview and the review |
| How to navigate this codebase with the chosen tools | `.agents/rules/code-navigation.md` | this skill, from a survey and one probe per tool |
| Which skill does which wiki job, how to search here | `AGENTS.md`, between `<!-- adlc:begin wiki -->` and `<!-- adlc:end wiki -->` | `toolset.py wiki-block --write`, never by hand |
| The team's own sections and settings | `AGENTS.md`, outside the markers | the team; this skill never edits them |

## Modes

| Mode | What runs | Status |
|---|---|---|
| **first-run** | Full setup: review of what exists + mechanical scan + tribal interview + write (or **augment**, non-destructively) `AGENTS.md`, the rule files and the tool configuration | **Implemented** |
| **tools** (`/project-profile tools [service]`) | The review (Step 1) and the tool configuration (Steps 6b, 6c and the wiki section) only: no scan, no interview, no change to the commands. For a service that already has its `AGENTS.md`, and at a vault root for the vault's own section and permission lines | **Implemented** |
| **rule** (`/project-profile rule "<directive>"`) | Writes one rule file from a sentence and adds its index row (Step 6, one rule) | **Implemented** |
| **refresh** | Re-scan mechanical sections only, show diff, leave tribal sections untouched | Not yet (deferred) |
| **status** | Show rule count, pruning candidates, conflicts | Not yet (deferred) |

## Steps to follow when invoked

### Step 0 — Resolve target path

If the user gave a path, use it. Otherwise use the current working directory.

```bash
TARGET="${1:-$PWD}"
TARGET=$(cd "$TARGET" && pwd)  # absolutize
```

If `$TARGET` isn't a directory, abort with a clear error.

**Find the vault.** The toolset comes from a vault's `AGENTS.md`. `$TARGET` is a vault root when it has `wiki/` and an `AGENTS.md` with `Mode:`; it is a service of a vault when `$TARGET/../..` is one (`services/<name>`); otherwise there is no vault, and the toolset is read from `$TARGET` itself with its defaults. Resolve the plugin root as the other skills do and keep both:

```bash
PLUGIN_ROOT="${CLAUDE_PLUGIN_ROOT:-$(ls -d "$HOME"/.claude/plugins/cache/*/adlc/*/ 2>/dev/null | sort -V | tail -1 | sed 's:/$::')}"
TOOLSET="python3 $PLUGIN_ROOT/skills/wiki/scripts/toolset.py --vault $VAULT"
```

**At a vault root** the skill does not scan for build commands (a vault has none) and does not rewrite the vault's `AGENTS.md`: it runs the **tools** mode for the vault (the wiki section, the permission lines), then lists each service under `services/` with what it lacks (no `AGENTS.md`, no code-navigation rule, no wiki section) and offers to run on each.

### Step 1 — Review what exists

Read before you write. The project may already say half of what this skill would produce, in three files that disagree. Check for any of:

- `$TARGET/AGENTS.md`
- `$TARGET/CLAUDE.md`
- `$TARGET/.cursorrules` or `$TARGET/.cursor/rules/`
- `$TARGET/CONVENTIONS.md` (Aider's format)

If `AGENTS.md` already exists, **stop** and ask the user:

> "AGENTS.md already exists at $TARGET. First-run can **augment** it non-destructively: I'll back it up to `AGENTS.md.bak`, refresh the mechanical sections from a fresh scan, merge in your tribal answers, and preserve verbatim every section I don't own. Options: (1) back up and augment, (2) cancel."

Default to (2) cancel unless the user explicitly says proceed. When the user proceeds, **hold onto the existing file's full contents** — Step 5 merges the composed sections *into* it rather than replacing it, and Step 7 backs it up before writing. Never discard the existing content on this path.

If `CLAUDE.md` / `.cursorrules` / `CONVENTIONS.md` exist but no `AGENTS.md`, note them in the output and proceed — we'll cross-reference and not duplicate their content.

Then review the rest, and show the operator one table before anything else runs:

| What | Where to look | What to report |
|---|---|---|
| Directives already written | the context files above, `.agents/rules/*.md`, the Don't lists of `.claude/agents/*.md` | each directive once, with the file it came from; the same directive in two files; two directives that contradict each other |
| Rule files | `.agents/rules/_index.md` and the files beside it | rules with no index row, index rows with no file |
| Local workers | `$TARGET/.claude/agents/*.md` | each worker's `tools:` list: does it have `Skill` and the MCP tools the toolset names; does its body send wiki work to the skills |
| The toolset | `$TOOLSET show` and `$TOOLSET check` | the chosen tools, and each one `ok` or `missing` on this machine with its install line |
| Permission lines | `$TOOLSET allow` | each line `present` or `missing` in the vault's `.claude/settings.json` |
| The plugin's wiki section | `$TOOLSET wiki-block [service] --check` | `current`, `out of date` or `missing` |
| The code-navigation rule | `.agents/rules/code-navigation.md`, or a `## Code navigation` section in an older `AGENTS.md` | present with dated probes, present without, or absent while `code-nav` names `semble`, `serena` or `idea` |

Report the table as findings, not as changes: nothing is written in this step. A contradiction between two existing directives is a question for the operator (one question, both sources quoted), never settled by this skill. In **tools** mode, go from here to Step 6b.

### Step 2 — Dispatch mechanical-scanner subagent

Dispatch ONE `mechanical-scanner-subagent` (defined in `agents/mechanical-scanner-subagent.md`):

```
Agent tool call:
  subagent_type: "mechanical-scanner-subagent"
  description: "Scan project configs for AGENTS.md mechanical sections"
  prompt: |
    target_path: <TARGET absolute path>
    existing_agents_md: <"none" or contents of existing AGENTS.md if any>
```

Wait for the subagent's response. It returns a structured markdown summary in its message — there's no file output for this scanner.

Parse the response. Extract:
- The "Detected stack" block (for the user's situational awareness)
- The "Proposed AGENTS.md sections" block (for composition into the final file)
- "Notes for the main agent" (surface to the user before the interview)

### Step 3 — Show the user what was detected

Print a brief summary to the user, like:

```
Detected: TypeScript / Next.js / pnpm / vitest / eslint
Test command (from CI): pnpm test --reporter verbose
Lint command: pnpm lint
Build: pnpm build
Notes from scanner:
  - Two test commands found (unit + e2e). Recommend noting both.
  - .nvmrc pins Node 22.
```

Then prompt:

> "Mechanical sections look right? [y / edit]"

If the user wants to edit, accept their inline edits before proceeding. Don't write to disk yet.

### Step 4 — Tribal interview

Conduct a SHORT structured interview. Ask one question at a time, accept free-form answers, allow "skip" or "n/a" for each. Limit to these four questions — do not extend:

> Q1: **Anything I should never touch?** (Examples: legacy modules, generated code, vendored libs. Free-form, or "none".)
>
> Q2: **Use X not Y rules?** (Examples: "use httpx not requests", "Result types not exceptions", "no print() in production code". Free-form list, or "none".)
>
> Q3: **Code generations to mark?** (For brownfield repos with multiple eras of code. Format: `current: <glob>; legacy: <glob>; transitional: <glob>`. Or "none".)
>
> Q4: **Style for new code (vs legacy)?** (One or two sentences on what new code should look like. Or "none".)

Skip a question the review already answered: show what Step 1 found for it ("CLAUDE.md already says: never edit `src/legacy/`") and ask only whether it still holds.

If the user gives "none" / "skip" to all four, that's fine — proceed with mechanical-only AGENTS.md. The point of asking is to give the human a chance to add the only kind of content empirically known to help.

### Step 5 — Compose AGENTS.md

Build the file in this exact structure. **Do not add a "Project overview" section** (AGENTbench: net-negative). **Do not paraphrase README.**

```markdown
# AGENTS.md

> Cross-tool agent context for this project. Read by Codex, Cursor, Copilot, Aider, Claude Code, and other AGENTS.md-compatible agents.

## Build & Test

[mechanical-scanner output, exact commands]

Test globs: [the paths the tester may write, e.g. `*.test.* *.spec.* *.itest.* tests/** e2e/**`, plus any file the suite regenerates; read by the `/adlc` footprint check]
Footprint exempt: [only when the service writes run records outside `wiki/`: the paths the dispatcher, reviewer and verifier write during a story; default `wiki/**`]

## Linting & Formatting

[mechanical-scanner output, exact commands]

## Language Version

[from mechanical-scanner if detected; omit section otherwise]

## Code Generations

[from Q3 if user provided; omit section otherwise]

Example:
- Current style: src/api/v3/**, src/services/v3/**
- Legacy (do not copy patterns from): src/legacy/**, src/api/v1/**
- Transitional: src/api/v2/** (reference only, not as analogue)

## Rules

The project's rules are files in `.agents/rules/`, one rule per file, listed with their scope in `.agents/rules/_index.md`. Read the index; open a rule when its scope matches the files you touch. Add one with `/project-profile rule "<directive>"`.

## Cross-references

[only include if other context files were detected in Step 1]

- `CLAUDE.md` — Claude Code tool-specific notes
- `.cursor/rules/` — Cursor tool-specific rules
- `CONVENTIONS.md` — superseded; consider migrating into this file
```

The six headings above are the **skill-owned sections**, the only ones this skill generates or rewrites: `Build & Test`, `Linting & Formatting`, `Language Version`, `Code Generations`, `Rules`, `Cross-references`. There is no `Conventions` section any more: the answers to Q1, Q2 and Q4 become rule files (Step 6), so `AGENTS.md` does not grow with every lesson. The plugin's wiki section (between the `adlc:begin wiki` and `adlc:end wiki` markers) is not composed here; the script writes it after the file is saved (Step 7).

**If there is NO existing AGENTS.md** (the clean-slate case), write exactly the template above and skip to Step 6.

**If an existing AGENTS.md was detected in Step 1** (the augment path), do NOT emit the bare template — it would drop the user's custom content (this is [[Project Profile Skill Suite]] DEFECT-001). Instead **merge** the composed sections into the existing file:

1. Split the existing file into a preamble (the title line and anything above the first `##`) plus its `##` sections, keeping their original order.
2. **Skill-owned sections** that appear in the existing file: replace the body.
   - Mechanical sections (`Build & Test`, `Linting & Formatting`, `Language Version`) → the fresh scan output (configs are the source of truth; the scan wins).
   - `Code Generations` → the **union** of the existing lines and the new interview answer, deduplicated, existing lines preserved.
   - An existing `Conventions` section (written by an earlier version, or by hand) is **kept verbatim** unless the operator accepts moving it: offer once, "move these N directives into rule files and replace the section with the Rules pointer? [y / keep]". On yes, each directive becomes a rule file with `source: existing:AGENTS.md` and the section is removed in the same write; on keep, nothing in it changes. An existing `## Code navigation` section is treated the same way, and moves into `.agents/rules/code-navigation.md`. Never silently drop a directive the user already had.
3. **Skill-owned sections missing** from the existing file → append them (only the non-empty ones), following the template's section order.
4. **The plugin's marked section**, when the file has one: leave the markers and what is between them exactly as they are; the script rewrites it in Step 7.
4a. **Every other `##` section** — anything not in the skill-owned set (e.g. `wiki/` topology, ADLC, project-specific sections) — **preserve verbatim, in its original position and order.** These are the sections the scan can't reproduce; losing them is the defect. When unsure whether a heading is skill-owned, treat it as foreign and preserve it.
5. Keep the preamble; if the existing preamble differs from the template's one-line banner, keep the existing one.

**Engineering method.** When the vault's `Toolset:` block says `engineering: ub-mode` (`python3 <plugin>/skills/wiki/scripts/toolset.py --vault <vault> show --key engineering`), add the quality-tool rows to `Build & Test` and a `## How we change code` section with the four-point definition of done, from the template in `skills/wiki/references/engineering-ub-mode.md` § The service AGENTS.md. Treat `How we change code` as skill-owned. When the block says `layout: worktrees`, add one line under the title: this folder is branch `<service>`, checked out as a worktree, and its documentation is in `service-wikis/<service>/` on the main branch.

**Team choices stay at the vault level.** `How we change code` is the service's gates; the team's branching, review and definition-of-done rules are the vault `AGENTS.md`'s `## How we work` section (`skills/wiki/references/records.md` § Team choices), which the wiki scaffold writes. Never file a team or tool choice the interview surfaces as a decision record; name the section it belongs in. When the vault has a `catalog-info.yaml` and the service has none, propose one (`kind: Component`, `spec.system` naming the vault's system, `spec.owner` from `Roles:`) and write it only if the operator agrees.

Target length: under 2K tokens total for the **skill-owned** content. If the file exceeds 3K tokens, push back: AGENTbench shows costs ramping without benefits beyond ~2K. On the augment path the cap applies to skill-owned sections only — never truncate a preserved foreign section to hit a token target.

### Step 6 — Write the rules

```bash
mkdir -p "$TARGET/.agents/rules"
```

One rule per file, `$TARGET/.agents/rules/<slug>.md`, the slug from the rule's title in lower case with hyphens. Where the rules come from:

- **The interview** (Q1, Q2, Q4): each directive is one rule, `source: interview`.
- **The review** (Step 1): directives found in `CLAUDE.md`, `.cursorrules`, `CONVENTIONS.md` or a local worker's Don't list. Propose them as a list; the operator strikes the ones that no longer hold. `source: existing:<file>`. The original file is not edited.
- **The toolset**: the code-navigation rule (Step 6b), `source: toolset`.

A rule file:

```markdown
---
type: rule
title: "Use httpx, not requests"
scope: "src/**"            # the glob the rule applies to; "*" for the whole repository
source: interview          # interview | existing:<file> | scan | toolset
created: YYYY-MM-DD
---

Use httpx, not requests.

**Why:** the retry and timeout policy is built on the httpx client in `src/http/`.
```

Rules for the rules:

- **A directive, then the reason.** The first line says what to do or never do, concretely. `**Why:**` is one line and is left out when the operator gave none; never invent a reason.
- **A scope.** A rule about one folder names the folder. The dispatcher puts a rule into a worker's packet when its scope matches the files a story touches, so a rule scoped `*` reaches every worker: keep those few.
- **Never overwrite a rule file.** A second rule with the same slug is a conflict: show both and ask.
- **Ten lines at most.** A rule that needs more is two rules, or a page in the wiki that the rule links.

Then write `$TARGET/.agents/rules/_index.md`, one row per rule, newest last:

```markdown
---
type: index
title: "Project Rules Index"
updated: <YYYY-MM-DD today>
---

# Project Rules Index

One rule per file. Read this table; open a rule when its scope matches the files you touch. Add a rule with `/project-profile rule "<directive>"`.

| Rule | Scope | Source | Created | One-line summary |
|---|---|---|---|---|
| [use-httpx-not-requests](use-httpx-not-requests.md) | `src/**` | interview | 2026-12-19 | Use httpx, not requests |
```

**The `rule` mode** runs this step for one sentence: ask for the scope when the directive does not name one, check the index for a rule that already says it or contradicts it, write the file and the row.

### Step 6b — The code-navigation rule (when the toolset names `semble`, `serena` or `idea`)

Workers get this rule in every packet, so each line is something you checked on this checkout, with the date. A line you could not check says so. Never copy a claim about what a tool covers from the tool's documentation.

1. **Survey.** `$TOOLSET survey <service or $TARGET>` prints the file extensions by count, each marked `code`, `docs`, `config` or `not indexed` from Semble's own list. The extensions with source in them that are `not indexed` are the "find with Grep" lines.
2. **Probe Semble**, when chosen: one `mcp__semble__search` (or `semble search` on the CLI) with `repo` set to `$TARGET`, `content="code"` and a symbol the scan saw; one with `content="docs"` when the repository has Markdown or HTML. Record what came back: a hit in this checkout, or nothing.
3. **Probe Serena**, when chosen: `mcp__serena__initial_instructions`, then a symbols overview (`s.lsp.get_symbols_overview`) of one source file per main language from the survey. Record which languages answered, and **which folder Serena has as its project**: the server takes its project from the directory the session started in, so from a vault root it may see the vault and not this service. When it does, the rule says how this service is opened (the path to activate), and the operator decides whether to register the server per service.
4. **Probe the IDE server**, when chosen: `mcp__idea__search_symbol` with the `projectPath` that contains the service (the vault root when services are linked into it). "Unable to determine the target project" means the IDE is not open: write `Not checked: the IDE was not running`, never a guess.
5. **Write** `.agents/rules/code-navigation.md` from the template in the plugin's `skills/wiki/references/toolset.md` § What the service adds, with `scope: "*"` and `source: toolset`, and its index row. Re-running replaces this one rule file (it is the skill's own); every other rule file is left alone.

With `code-nav: graphify` only, the rule is two lines: where `graphify-out/` is, and that the graph skills answer structure. With `none`, no rule is written.

### Step 6c — Configure the tools for the flow and its subagents

Three things make a chosen tool usable by a worker: the server is registered, the permission line exists, and the worker's tool list has it. Check each and propose the fix. Nothing in this step is written before the operator accepts it in Step 7.

1. **Servers.** For each `missing` line of `$TOOLSET check`, show the install command from `toolset.md` § Installing the servers. The operator runs it; this skill never installs a tool or registers a server.
2. **Permission lines.** For each `missing` line of `$TOOLSET allow`, propose adding the rule to `permissions.allow` in the vault's `.claude/settings.json` (create the file from the plugin's `skills/wiki/references/permissions.md` template when the vault has none). Add; never remove or reorder what is there. `mcp__idea__rename_refactoring` goes to `ask`, not `allow`. A standalone repository with no vault gets the same lines in its own `.claude/settings.json`.
3. **Local workers.** For each `$TARGET/.claude/agents/*.md` with an explicit `tools:` list, propose adding `Skill` and the MCP tools the toolset names (`mcp__semble__*`, `mcp__serena__*`, the IDE server's read set) when they are absent, and one line in its body, "Wiki work goes through the plugin's skills: `wiki-query` (`locate`) to find a page, `obsidian-markdown` to write one", when the body has no such rule. A local worker with no `tools:` line inherits every tool and needs only the body line. Never rewrite the rest of a local worker: its bindings are the repository's own knowledge.
4. **The plugin's workers** need nothing here: their tool lists already carry `Skill` and the MCP tools, and the plugin's `SubagentStart` hook adds the vault's hint to each of them at start.

### Step 7 — Show the user what will be written

Print the full proposed AGENTS.md, the list of rule files with their first lines, the code-navigation rule in full, and the configuration changes of Step 6c (each permission line, each local worker's tool list before and after). Prompt:

> "Looks good? [Accept / Edit / Reject]"

- **Accept**: on the augment path, first back up the existing file — copy `$TARGET/AGENTS.md` to `$TARGET/AGENTS.md.bak` (if `.bak` already exists, use `.bak.1`, `.bak.2`, … so no prior backup is clobbered). Then write the composed/merged content to `$TARGET/AGENTS.md`. Confirm both paths (and the backup) on the augment path; just the path on the clean-slate path.
- **Edit**: accept inline edits, then write (same backup step on the augment path).
- **Reject**: don't write anything; report "AGENTS.md not created." (No backup is made — nothing was touched.)

The operator may accept the parts separately ("the rules yes, the permission lines no"); write only what was accepted.

**Then write the plugin's section.** After `AGENTS.md` is saved, run `$TOOLSET wiki-block <service> --write` for a service (`$TOOLSET wiki-block --write` at a vault root). It puts `## Working with the wiki` between the markers: where the wikis are, which skill does which wiki job, how to search with this vault's tools, where the rules are. It replaces only what is between the markers and reports `appended`, `replaced` or `unchanged`. Never write or edit that section by hand, and never put anything else between the markers. A repository with no vault and no `wiki/` gets no section.

### Step 8 — Append to wiki/log.md (if adlc wiki present)

If `$TARGET/wiki/log.md` exists, prepend a log entry:

```markdown
## [YYYY-MM-DD] project-profile | First-run setup
- Type: skill execution
- Created: AGENTS.md, .agents/rules/_index.md, N rule files          # clean-slate path
- Tools: <code-navigation rule written or "none chosen">; permission lines added: <n>; local workers updated: <n>; wiki section: <appended | replaced | unchanged>
- Detected stack: <one-line summary from scanner>
- Tribal answers given: <count of non-"none" responses>
- Existing context files cross-referenced: <CLAUDE.md, .cursorrules, etc., or "none">
```

On the augment path, record it as a merge instead of a creation:

```markdown
## [YYYY-MM-DD] project-profile | First-run augment
- Type: skill execution
- Augmented: AGENTS.md (backed up to AGENTS.md.bak); rule files written: <n>; directives moved out of AGENTS.md: <n or "kept">
- Tools: <as above>
- Detected stack: <one-line summary from scanner>
- Tribal answers given: <count of non-"none" responses>
- Skill-owned sections refreshed: <list>
- Foreign sections preserved: <list, or "none">
```

If no adlc wiki present, skip this step. The skill is useful in projects without a wiki too.

**Seed the review policy.** If `$TARGET/wiki/` exists and `$TARGET/wiki/reviews/_policy.md` does not, write it from the template in the plugin's `skills/wiki/references/review-policy.md`: fill `service` and `updated`, and add to Exclusions any generated or vendored paths the scanner found. Show it with the AGENTS.md proposal and write it only on accept. Never overwrite an existing policy. Add `reviews/_policy.md` to the log entry's created list.

### Step 9 — Report to the user

Brief confirmation:

```
project-profile complete:
  $TARGET/AGENTS.md (NN tokens)
  $TARGET/.agents/rules/ (N rules, listed in _index.md)
  $TARGET/.agents/rules/code-navigation.md (probed: Semble code and docs, Serena TypeScript; not checked: the IDE server)
  Permission lines added: N; still missing: <lines the operator declined, or "none">
  Tools to install: <the commands for each missing server, or "none">
  The plugin's wiki section in AGENTS.md: appended

Next steps:
  - Use the project normally; agents read AGENTS.md and the rules index upfront.
  - When you correct an agent's behavior in chat into the right pattern,
    run /project-profile rule "<the directive>" to keep the lesson.
  - After a change to the vault's Toolset block, run /project-profile tools.
```

## Hard rules

1. **Never write AGENTS.md without explicit user accept.** Step 7 is mandatory.
2. **Never paraphrase README into AGENTS.md.** AGENTbench: net-negative.
3. **Never invent commands.** If the scanner reports "(not detected)", leave the slot honest.
4. **Cap at 4 tribal questions.** Adding more burns user patience without proportional gain.
5. **Default to "skip" being acceptable.** Mechanical-only AGENTS.md is still useful.
6. **Never drop a section you don't own.** When augmenting an existing AGENTS.md, preserve every foreign `##` section verbatim and back the file up before writing. Overwriting custom sections with a mechanical-only template is DEFECT-001 — the exact regression this skill must not reintroduce.
7. **Never edit between the plugin's markers by hand, and never edit the team's text outside them.** The marked section is written by `toolset.py wiki-block --write` only.
8. **Never state that a tool covers a language or a file type without a probe.** A line in the code-navigation rule carries its date or says "not checked".
9. **Never install a tool, register a server, add a permission line or change a worker's tool list without the operator's accept.**
10. **Rules go to rule files.** `AGENTS.md` gets the pointer, never the rule.

## Known limitations (intentional, deferred)

- **Rules are not enforced.** Nothing checks that an agent read a rule; the dispatcher inlines the rules whose scope matches a story's files into the packet (`/adlc` Step 2.3), which is the only delivery path that does not depend on the agent opening the index.
- **No dedicated refresh mode yet.** When configs drift, re-running first-run now **augments** safely (mechanical sections refresh from the fresh scan; foreign sections are preserved; the prior file is backed up to `.bak`) — no hand-merge required. A dedicated `--refresh` that shows a section-level diff and leaves tribal sections untouched is still deferred to step 4 of the implementation sequence.
- **No status mode yet.** No `--status` flag for rule-count/health output.
- **No per-subdirectory AGENTS.md.** Monorepos with multiple subprojects get only a root-level file.
- **No CLAUDE.md @path imports.** If user wants Claude Code to specifically link to AGENTS.md, they add the import manually.

## Connections

- [[Project Profile Skill Suite]] — design doc this implements
- [[Project Profile]] — broader concept
- [[AGENTS.md]] — output format spec
- [[evaluating-agents-md-eth]] — empirical caveats baked into this skill
- `agents/mechanical-scanner-subagent.md` — the subagent this skill dispatches
