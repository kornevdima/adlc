---
name: wiki-query
description: "Answer questions using the Markdown wiki vault and the code-navigation tool the vault's toolset names (the graphify code graph, or Semble search). Reads hot cache first, routes code-structural questions to the graph CLI or to Semble, narrative questions to wiki pages. Synthesizes answers with citations. Files good answers back as wiki pages. Supports quick, standard, and deep modes, and auto-scales to large / ADLC vaults with locate-first + bounded-recursion reads (RLM-style). Has a locate mode that finds pages without answering (Semble docs search when the toolset names Semble, the index and grep otherwise), which the delivery workers and the dispatcher use instead of grepping the vault. Triggers on: locate, find the page for, is there a record of, where is the page, what do you know about, query:, what is, explain, summarize, find in wiki, search the wiki, based on the wiki, wiki query quick, wiki query deep, what calls X, where is X defined, how does A connect to B."
---

# wiki-query: Query the Wiki

The wiki has already done the synthesis work. Read strategically, answer precisely, and file good answers back so the knowledge compounds.

---

## Query Modes

One mode that finds and three that answer. Choose by what the caller needs.

| Mode | Trigger | Reads | Token cost | Best for |
|------|---------|-------|------------|---------|
| **Locate** | `query locate: ...`, "find the page for", "is there a record of"; every worker and dispatcher lookup | frontmatter of the hits only | ~300-800 | Finding a page or a prior record; no answer is written |
| **Quick** | `query quick: ...` or simple factual Q | hot.md + index.md only | ~1,500 | "What is X?", date lookups, quick facts |
| **Standard** | default (no flag) | hot.md + index + 3-5 pages (or graph commands) | ~3,000 | Most questions |
| **Deep** | `query deep: ...` or "thorough", "comprehensive" | Full wiki + optional web | ~8,000+ | "Compare A vs B across everything", synthesis, gap analysis |

---

## Locate Mode: Find a Page, Do Not Answer

Use it whenever the need is a page and not an answer: the story a ruling belongs to, a prior census, the decision behind a rule, whether a work item already has a page. The delivery workers and the dispatcher call this mode instead of grepping the vault. A grep finds a word; this finds the page that means it, and returns the exact name to link.

Take the steps in order and stop at the first that settles the lookup.

1. **An exact id or page name.** Glob the filename in the product wiki and the code wikis (`wiki/**/<ID>*.md`, `services/*/wiki/**/<ID>*.md`, `service-wikis/**/<ID>*.md`). An id that has no page of its own is a register row: read its `### <ID>` entry in `wiki/glossary.md`. With `wiki/index.json`, `jq -r '.pages[] | select(.name|startswith("<ID>")) | .path' wiki/index.json`.
2. **By meaning, when the vault's `Toolset:` block names `semble`** (`toolset.py --vault . show --key code-nav`). One docs search over every wiki at once:
   - MCP: `mcp__semble__search` with `repo` set to the list of wiki folders (`["<vault>/wiki", "<vault>/services/<svc>/wiki", ...]`, or `service-wikis/<svc>` under `layout: worktrees`), `content="docs"`, `top_k=8`, `max_snippet_lines=3`, and a query that says what the page is about in the vault's own words.
   - CLI, when the MCP tool is not available: `semble search "<query>" wiki services/*/wiki --content docs -k 8 --max-snippet-lines 3` (`uvx --from "semble[mcp]==0.7.0" semble` when `semble` is not on `PATH`).
   - `mcp__semble__find_related` on a hit's file and line gives the neighbouring pages (the stories of the same feature, the records of the same story).
3. **By meaning, without Semble.** `wiki/index.json` filtered by `type`, `tags` or `feature`; else `rg -l -i "<term1>|<term2>" wiki services/*/wiki service-wikis 2>/dev/null | head -20` on two or three terms; else the `_index.md` of the folder the filing table names for that kind of page.
4. **Confirm each hit from its frontmatter** (the first 15 lines: `title`, `type`, `status`, `updated`). Drop a page with `status: superseded` or `dropped` unless the caller asked for history.

Return rows and nothing else, eight at most:

```
wiki/user-stories/US-012-004 Reset password.md:1 | user-story | in-progress | the story the ruling is about
wiki/decisions/DEC-007 Token lifetime.md:14 | decision | active | names the lifetime the story relies on
```

Rules:

- **A hit is a lead.** The caller reads the page before it states what the page says; a snippet is never quoted as the page's content.
- **Link with the name that came back.** A wikilink to a located page uses the filename stem from the row, copied, never a title retyped from memory. A retyped title is how a link stops resolving.
- **Nothing found is an answer.** Say `no page found for <query>` and how you searched (Semble docs, index, grep). The caller then files the page or reports the gap; it does not search again by another route.
- **Locate with this mode, count with Grep.** Every occurrence of a literal (all pages that mention an id) is a Grep with a count, in any toolset.
- **No sub-agents and no page loads** in this mode. It is safe to call from inside a worker.

---

## Vault Scale: Calibrate the Read Strategy

The modes above choose **depth**. Vault **size** chooses *how* to read. Calibrate automatically, no flag needed:

- **Small vault (under ~50 pages, single wiki):** the tiered load is fine. Read `hot.md` then `index.md` then a few pages directly. Do not recurse.
- **Large vault (50+ pages, or an ADLC vault with code wikis under `services/*/wiki/` or `service-wikis/*/`):** do not load the index plus pages into context (that invites context rot). Switch to **locate-first + bounded recursion** (see the large-vault section below). This applies the Recursive Language Model pattern: the vault is the environment, bash is the REPL.

Detect scale cheaply before deciding:

```bash
find wiki -name '*.md' | wc -l          # page count
ls -d services/*/wiki service-wikis/* 2>/dev/null   # ADLC code wikis present? (symlink or worktree layout)
```

When the count is large or service wikis exist, prefer locate-first.

---

## Code-Structural Questions: Consult the Code-Navigation Tool First

**If the question is code-structural, route it to the tool the vault's `Toolset:` block names (`code-nav`; `skills/wiki/references/toolset.md`) before reading wiki pages: graphify when the block names it, or when there is no block and `graphify-out/graph.json` exists; Semble when the block names `semble`; the JetBrains IDE server when it names `idea`.**

With the **IDE server** (`idea`): `mcp__idea__search_symbol` with the open project's `projectPath` (the service's code-navigation rule (`.agents/rules/code-navigation.md`) names it), `get_symbol_info` at the hit for the signature and docs, `analyze_calls` for "what calls X" with the exact signature it returns; cite `file:line`.

With **Semble**: call `mcp__semble__search` with `repo` set to the service checkout and `content="code"` (`"all"` to include templates and docs), read the function at the returned file and line, and use `mcp__semble__find_related` for its siblings and callers; cite `file:line` in the answer. The graph CLI below does not apply then.

The graph carries the truth about *what calls what* — at a fraction of the token cost of reading source files. The wiki carries the truth about *why decisions were made*. Both layers, different purposes.

### Routing decision

A question is **code-structural** (consult the graph) if it asks about:

- **Calls / dependencies**: "what calls X?", "what does X depend on?", "where is Y used?"
- **Connections**: "how does A connect to B?", "what's between auth and the database?"
- **Definitions / locations**: "where is X defined?", "what file holds Y?"
- **Cluster / module questions**: "what's in the auth module?", "what does the contact form pipeline include?"

A question is **narrative** (skip the graph, go straight to wiki) if it asks about:

- "Why did we pick X?" — rationale lives in `wiki/decisions/`
- "What's our consent strategy?" — concepts in `wiki/concepts/`
- "What's the project about?" — context in `wiki/index.md`, `wiki/sources/`
- "What changed last week?" — operational state in `wiki/log.md`, git history

When in doubt, check `wiki/hot.md` first — its graph snapshot lists god nodes and community labels, which tells you whether the entities mentioned in the question even exist in the graph.

### Three graph primitives — prefer the dedicated skills

adlc ships three skills that wrap graphify's query side. **Use them when the user invokes them directly** (or when the question maps cleanly to one shape):

| User question shape | Skill to dispatch |
|---|---|
| "What is X?" / "What does X touch?" / single-node lookup | [`graphify-explain`](../graphify-explain/SKILL.md) |
| "How does A reach B?" / two-node trace | [`graphify-path`](../graphify-path/SKILL.md) |
| Open-ended: "what's in the auth area?" / "what touches the database?" | [`graphify-query`](../graphify-query/SKILL.md) |

Each skill handles its own interpreter resolution and graph-existence checks. **From `wiki-query`, you can shell out directly** when ambient routing makes sense (no need to invoke the skill machinery for a single CLI call):

```bash
# Resolve interpreter (same pattern the dedicated skills use)
PYTHON=""
PIN_FILE="graphify-out/.graphify_python"
if [ -f "$PIN_FILE" ]; then
    PINNED=$(cat "$PIN_FILE")
    [ -x "$PINNED" ] && "$PINNED" -c "import graphify" 2>/dev/null && PYTHON="$PINNED"
fi
[ -z "$PYTHON" ] && for cand in python3 python; do
    command -v "$cand" >/dev/null 2>&1 && "$cand" -c "import graphify" 2>/dev/null && { PYTHON="$cand"; break; }
done
[ -z "$PYTHON" ] && { echo "graphify not installed. Install: pip install graphifyy"; exit 1; }

# Pick one of the three primitives based on the question shape
$PYTHON -m graphify explain "submitToHubSpot"
$PYTHON -m graphify query "auth refresh" --budget 1500
$PYTHON -m graphify path "ContactForm" "HubSpot Forms API v3"
```

Read the output as plain text — graphify formats it for an LLM to consume directly.

### After consulting the graph

The graph tells you the **structure**. To explain *what it means*, also read:

1. The relevant `wiki/code/_COMMUNITY_NN_*.md` page — community summary with cluster context
2. Any `wiki/decisions/*.md` that mentions the entities — the *why* behind the structure
3. Raw source files — last resort, when the graph + wiki page lack detail

### Citation format

When the answer used the graph, cite it explicitly:

> `submitToHubSpot()` is called by `onSubmit` in `ContactForm.tsx`. The function lives in cluster *Contact Form Submission Pipeline* (community 14, cohesion 0.25).
>
> _(Sources: `graphify-out/graph.json` via `graphify explain "submitToHubSpot"`; cluster: [[code/_COMMUNITY_14_contact_form_submission_pipeline]])_

---

## Quick Mode

Use when the answer is likely in the hot cache or index summary.

1. Read `wiki/hot.md`. If it answers the question, respond immediately.
2. If not, read `wiki/index.md`. Scan descriptions for the answer.
3. If found in index summary, respond and do not open any pages.
4. If not found, say "Not in quick cache. Run as standard query?"

Do not open individual wiki pages in quick mode.

---

## Standard Query Workflow

1. **Read** `wiki/hot.md` first. It may already have the answer, AND its graph snapshot tells you which entities exist in the code graph.
2. **Decide**: code-structural or narrative? (See routing decision above.)
3a. If **code-structural** and the toolset names graphify (`graphify-out/graph.json` present):
    - Run the appropriate `graphify explain | query | path` command
    - Read the relevant `wiki/code/_COMMUNITY_*.md` for cluster context
    - Read `wiki/decisions/` only if the question asks *why*, not *what*
3a'. If **code-structural** and the toolset names Semble:
    - `mcp__semble__search` on the service repo; read the file at the returned line; `find_related` for neighbours
    - Cite `file:line`; read `wiki/decisions/` only for *why*
3a''. If **code-structural** and the toolset names the IDE server (`idea`):
    - `mcp__idea__search_symbol` with `projectPath`; `get_symbol_info` at the hit; `analyze_calls` for callers
    - Cite `file:line`; an IDE that is not running means: say so and fall back to the wiki pages and Grep
3b. If **narrative**:
    - Find the pages with Locate mode (step 2 or 3 above); in a small vault, `wiki/index.md` is enough
    - Read 3–5 wiki pages, follow wikilinks to depth 2 for key entities
4. **Synthesize** the answer in chat. Cite sources — wikilinks for wiki pages, command output for graph queries.
5. **Offer to file** the answer: "This analysis seems worth keeping. Should I save it as `wiki/questions/answer-name.md`?"
6. If the question reveals a **gap**: say "I don't have enough on X. Want to find a source?"

---

## Deep Mode

Use for synthesis questions, comparisons, or "tell me everything about X."

1. Read `wiki/hot.md` and `wiki/index.md`.
2. Identify all relevant sections (concepts, entities, sources, comparisons).
3. Read every relevant page. No skipping.
4. If wiki coverage is thin, offer to supplement with web search.
5. Synthesize a comprehensive answer with full citations.
6. Always file the result back as a wiki page. Deep answers are too valuable to lose.

---

## Large-Vault Mode: Locate First + Bounded Recursion

For large or ADLC vaults, treat the wiki filesystem as the context environment and program over it instead of loading it. The agent already has bash, which is the precondition. (Basis: Recursive Language Models; calibrate per the reproduction critique that warns against over-recursion.)

1. **Peek.** Read `wiki/hot.md`. If it answers, stop.
2. **Locate (do not load).** Run Locate mode first: with Semble in the toolset, one docs search over every wiki returns the candidate set by meaning. The greps below are for a vault without Semble, for frontmatter fields and for exact ids. `rg` the query terms across `wiki/` and any code wiki (`services/*/wiki/`, or `service-wikis/*/` under `layout: worktrees`), targeting greppable frontmatter and `_index.md` files. Collect a bounded candidate set; do not read every match.
   ```bash
   rg -l -i "term1|term2" wiki services/*/wiki service-wikis 2>/dev/null | head -40
   rg -i "^(type|status|req_id|traces_to):" wiki/<folder> 2>/dev/null
   ```
   **Check the answer cache first:** `rg -l -i "term1|term2" wiki/questions` — past filed answers and cached sub-answers are the cheapest hits. Cite the page's `updated:` date; if the underlying area changed since, treat the cache as a lead, not the answer (records win).
   **If `wiki/index.json` exists**, use it as the locator instead of raw frontmatter greps — one file, one pass:
   ```bash
   jq -r '.pages[] | select(.type=="requirement" or (.tags|index("auth"))) | .path' wiki/index.json
   ```
   It is a generated mirror (see below): trust it to *find* pages, never to *answer* — and if its `generated` stamp predates recent work, regenerate before relying on it.
3. **Read or recurse.**
   - A handful of small pages: read the matched slices directly.
   - A large or dense area (e.g. all of `requirements/`, or one service's `specs/`): dispatch ONE sub-agent for that area with the sub-query. It reads the subtree and returns a condensed, cited answer (~1-2K tokens). This is the `rlm_query(sub_query, chunk)` step. Fan out independent areas **in parallel** (one message).
4. **Synthesize.** Combine the sub-answers, cite the pages, answer. File valuable answers to `questions/`.
5. **Cache the sub-answers.** A condensed area answer a sub-agent produced is worth keeping even when only part of it fed the final answer: file it to `questions/` with `type: question`, a `scope:` line naming the area it covers (e.g. `scope: requirements/`), and the page citations. Future queries grep-hit it in the Locate step and skip the recursion entirely.

### Guardrails

- **Bound depth to 1** (optionally 2 for service code wikis). Never recurse unbounded.
- **Calibrate.** If the candidate set is small, just read it; recursion only earns its cost on large or dense areas.
- **Terminate explicitly.** Fix the candidate set before recursing; no open-ended exploration.
- **Verify.** Require sub-agents to cite pages so you can spot-check; this limits error propagation.
- **Cost.** Sub-calls are blocking. Parallelize independent areas; do not chain them serially.
- **Cache staleness.** A cached sub-answer is a derived view: if any cited page's `updated:` is newer than the cache page's, re-derive instead of reusing.

### `wiki/index.json` (optional locator)

A machine-readable mirror of the vault's frontmatter, for vaults of 50 pages or more. How to generate it, and the format of `index.md` and the domain sub-indexes: `references/index-formats.md` in this skill's folder. `wrap-up` refreshes it each session and `wiki-lint` flags it when stale.

---

## Token Discipline

Read the minimum needed:

| Start with | Cost (approx) | When to stop |
|------------|---------------|--------------|
| hot.md | ~500 tokens | If it has the answer |
| `graphify explain "X"` | ~50–200 tokens | For "what is X / what touches X" — almost always enough |
| `graphify path "A" "B"` | ~100 tokens | When the question is about a specific dependency chain |
| `graphify query "..."` | up to `--budget` (default 2000) | For broader code-structural questions; lower budget when possible |
| `mcp__semble__search` | ~200–500 tokens | For "where is X / what does Y" when the toolset names Semble: the file and line, then one function read |
| `mcp__idea__get_symbol_info` | ~300–600 tokens | When the toolset names the IDE server: the signature with resolved types and the doc comment, often enough without a file read |
| Locate mode (`mcp__semble__search`, `content="docs"`) | ~300–800 tokens | To find wiki pages by meaning when the toolset names Semble: the rows, then the pages you need |
| index.md | ~1000 tokens | If you can identify 3-5 relevant pages |
| `wiki/code/_COMMUNITY_*.md` | ~200 tokens each | After a graph query, for cluster context |
| 3-5 narrative wiki pages | ~300 tokens each | Usually sufficient for *why* questions |
| 10+ wiki pages | expensive | Only for synthesis across the entire wiki |

If hot.md has the answer, respond without reading further. If a `graphify` command answers a code-structural question with a single cluster summary, do not also read source files — the graph already cited them.

---

## Filing Answers Back

Good answers compound into the wiki. Don't let insights disappear into chat history.

When filing an answer:

```yaml
---
type: question
title: "Short descriptive title"
question: "The exact query as asked."
answer_quality: solid
created: YYYY-MM-DD
updated: YYYY-MM-DD
tags: [question, <domain>]
related:
  - "[[Page referenced in answer]]"
sources:
  - "[[wiki/sources/relevant-source.md]]"
status: developing
---
```

Then write the answer as the page body. Include citations. Link every mentioned concept or entity.

After filing, add an entry to `wiki/index.md` under Questions and append to `wiki/log.md`.

---

## Gap Handling

If the question cannot be answered from the wiki:

1. Say clearly: "I don't have enough in the wiki to answer this well."
2. Identify the specific gap: "I have nothing on [subtopic]."
3. Suggest: "Want to find a source on this? I can help you search or process one."
4. Do not fabricate. Do not answer from training data if the question is about the specific domain in this wiki.
