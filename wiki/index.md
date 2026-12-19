---
type: meta
title: "Wiki Index"
updated: 2026-12-19
tags:
  - meta
  - index
status: evergreen
related:
  - "[[overview]]"
  - "[[log]]"
  - "[[hot]]"
  - "[[architecture/_index]]"
  - "[[concepts/_index]]"
  - "[[entities/_index]]"
  - "[[sources/_index]]"
  - "[[questions/_index]]"
  - "[[comparisons/_index]]"
  - "[[LLM Wiki Pattern]]"
  - "[[Hot Cache]]"
  - "[[Compounding Knowledge]]"
  - "[[Andrej Karpathy]]"
  - "[[Project Profile]]"
  - "[[AGENTS.md]]"
---

# Wiki Index

Last updated: 2026-12-19 | Total pages: 253 | Source pages: 101

Navigation: [[overview]] | [[log]] | [[hot]] | [[maintenance-triggers]] | [[architecture/_index|Architecture]]

---

## Open tasks

- [[ADLC v3 implementation plan]]: version 3 of the plugin, ten work packages; start with WP0 and WP1 (status: open)
- [[Operating model for adlc 1.3.0]] — the 1.3.0 plan from the operating-model research: fifteen items in seven blocks (product layer, work layer, decision kinds, spikes and routes, approvals, quotes, gates and drivers, portfolio and growth), one release, EGM moves to 1.4.0 (built as 1.3.0 on 2026-11-08; status: delivered)
- [[Integrate the wiki toolset into the ADLC workers]] — workers write into a vault they have no toolset for; three reinvention instances measured in one session (status: open)
- [[Operator profile - learn engagement style from corrections]] — `project-profile` covers the codebase, nothing covers the human running it; business-input vs fully-managed as the axis (status: open — smallest useful version shipped 2026-09-03, see its resolution log)
- [[Configurable subagent models per host]] — a hardcoded `model: sonnet` broke worker dispatch in a Copilot org without Claude models; design: no model in agents, `adlc:setup` writes per-host tiers to a user file, dispatchers pass `model` (status: postponed — low priority, operator 2026-10-02)
- [[Plugin eval suites for claude plugin eval]] — ruling 4: local evals before each version bump; 22 skill cases converted to `evals/` with fixtures (fast set green); graphify, pm-layer and new `adlc` / worker cases left (status: open)

### Resolved

- [[Configurable toolset for reader, code navigation and design]] — Obsidian in 34 and graphify in 40 plugin files, assumed rather than chosen; the operator reads vaults in wiki-renderer, navigates code with Semble and Serena, reviews design with impeccable and taste-skill. Fix: a `Toolset:` block in the vault AGENTS.md (reader, code-nav, design, design-system), `toolset.md` and `toolset.py`, every skill and worker conditional on it, the `feature-designer` worker; `idea` (the JetBrains IDE's MCP server) added as a fourth `code-nav` value. 1.1.0 (status: resolved 2026-11-04)
- [[One writing method for every human reader]] — vault-b/UP-001 to UP-005 and vault-c/UP-001: client packs that read as note dumps, drifting translations, dashes rewritten instead of swapped, corrections applied to one line, links that missed the deployed page. Fix: `writing-style.md` for every writer (identifiers never alone, change reports that read without the board), the `technical-writer` skill in place of `client-docs`, the `/adlc` and `wrap-up` reports reshaped. Unreleased (status: resolved 2026-10-20)
- [[Workers print secrets from env files]] — vault-a/UP-013: a `docker compose config` and a `sed` over `.env.local` put a dev private key into transcripts despite a packet rule. Fix: a worker Don't, `permissions.md` deny rules, and the `guard_env.py` PreToolUse hook that blocks env-file reads by any tool. Unreleased (status: resolved 2026-10-20)
- [[Contracts that prescribe mechanisms or skip the code]] — vault-a/UP-014, UP-017, UP-018 and vault-d/UP-003: packets that prescribe a mechanism, scenarios naming states and labels nobody checked, a moved source with unlisted readers, a grilling ruling with no row. Fix: four contract rules in `/adlc` Step 2.2, census items 7 and 8, reviewer dimension 8. Unreleased (status: resolved 2026-10-20)
- [[Hand-backs without the gates that cover the change]] — vault-a/UP-015 and UP-016: workers reported green without lint, typecheck, unit or the e2e that covered their change; a one-minute defect surfaced in a fifteen-minute verify. Fix: covering gates with no-pipe exit codes in builder and tester, `/adlc` § Accepting a hand-back, and the dispatcher's cheap gates before every verify. Unreleased (status: resolved 2026-10-20)
- [[Workers write to logs the dispatcher owns]] — vault-a/UP-021: a reviewer created `log.md` in a code wiki that keeps none, a verifier wrote the product log. Fix: workers write their record and report its path; the dispatcher logs it. Unreleased (status: resolved 2026-10-20)
- [[Pages carry their history inline]] — vault-e/UP-002: dated update and correction blocks, as-filed markers and "was X, now Y" wording inside pages; the plugin's own wrap-up told agents to write them. Fix: `writing-style.md` § Pages that stay current, per-folder `_changelog.md` from the scaffold, wrap-up and every page-writing skill and worker rewritten, `page_history_check.py` in lint. Unreleased (status: resolved 2026-10-21)
- [[Identifiers with no glossary]] — vault-e/UP-003: hundreds of register ids with no page to explain them. Fix: `wiki/glossary.md` per vault, `glossary.py build` from a Registers table in the page and `link --apply` for first mentions, template in `references/glossary.md`, lint check 8d. Unreleased (status: resolved 2026-10-21)
- [[Glossary reads story families as id clashes]]: vault-f/UP-001, stories numbered inside an epic, test cases named after a story and two-part decision prefixes were clashes or unlinked; one id grammar, shipped in 1.3.1 (status: resolved)
- [[BA workers copy commercial terms from a statement of work]]: vault-f/UP-002, effort and staffing figures written into pages and reported as left out; the class named in the worker rule and `commercial_check.py`, shipped in 1.3.1 (status: resolved)
- [[Loop state read from roll-ups instead of the planning records]]: vault-f/UP-003, a status reported from a stale ledger line; the story and epic pages are the loop's only input, `records_check.py`, shipped in 1.3.1 (status: resolved)
- [[Single plugin defects from a vault's occurrence table]]: twelve single events from one vault's ledger, each checked and fixed in 1.3.1: links in table cells, the index script's `--help`, the graph scan and update, BA worker hand-backs, the BA pass route, tests that never exit (status: resolved)
- [[Wiki work through skills, Semble search and rules as files]]: agents grepped the vault and lost links, Semble and Serena were never configured; `wiki-query` `locate`, the Skill tool for every worker, hooks that announce the toolset, rules as files, a marked wiki section in `AGENTS.md`, `/project-profile` review and tool configuration, 1.3.2 (status: resolved)
- [[Env-guard hook path is relative to the working directory]] — vault-e/UP-001: the cwd-relative hook command blocked every tool once the session's directory moved. Fix: `$CLAUDE_PROJECT_DIR` in an `if … fi` that fails open on a missing file, in the template and the docstring. Unreleased (status: resolved 2026-10-21)
- [[Workers and processes left running after hand-back]] — vault-a/UP-006 and UP-012: workers stay listed as live after handing back, and stray servers hold the e2e port. Fix: a "leave nothing running" rule in every Bash worker, a dispatcher check after each hand-back, and `wrap-up` step 7c. Follow-up vault-d/UP-001 and the shared-environment rules (no long-lived service as a background child, never recreate a container you didn't start). Unreleased (status: resolved 2026-10-17)
- [[Verification instruments that miss what they measure]] — vault-a/UP-007 to UP-009: UI measurement traps, dev-server connection failures read as code failures, wrapper scripts that drop runner flags. Fix: tester and verifier rules, plus `/adlc` Step 2.2. Unreleased (status: resolved 2026-10-17)
- [[Upstream channel from vaults to the plugin]] — lessons about the plugin had no route out of a vault (gap C, "tell the operator", was a conversation). Now `wiki/meta/adlc-upstream.md` per vault: entries are exported by `/adlc upstream` (a GitHub issue, or a manual hand-off) and closed by `upstream-shipped.md`. Vault-a seeded with UP-001 to UP-004. Unreleased (status: resolved 2026-10-04)
- [[Tester edits app code to prove a test bites]] — vault-a EPIC-002, seen 2× (US-175, US-179): the tester edited app code and reverted it, which neither the reviewer nor the verifier can see. Fix: the dispatcher's build snapshot (`refs/adlc/<story>/build-<n>`) plus a tester footprint check (`build_snapshot.py`); the tester never edits app code, not even temporarily. Follow-up UP-005 (1.0.8): code-wiki records are exempt from the footprint. Unreleased (status: resolved 2026-10-04)
- [[Dispatcher rules for writing ruling questions]] — two dispatcher lessons from vault-a's profile: cite the record (5×), outcome first (2×). Shipped as `/adlc` Step 2 § Writing a ruling question, with pointers from grilling, distill and `scope-analyst`, plus two `evals/adlc/` cases (they pass, and so does the no-plugin baseline). Follow-ups UP-010, UP-019 and UP-020 (1.0.8): § Claiming a cause or a fix, a bug page only after the cause is read, the run's state read from the ledgers after a resume or rewind. Unreleased (status: resolved 2026-10-04)
- [[Review the ADLC flow against the AI-Native SDLC Playbook]] — stage-by-stage review of `/adlc` against Anthropic's playbook; 8 rulings: 6 adopted, deploy as an optional `devops` worker, time metrics deferred (status: closed 2026-10-02)
- [[Wiki maintenance edits blocked in ADLC vaults]] — the epic close deletes the run ledger but leaves 20+ dead `[[_run …]]` links, and the permissions profile has no path for bulk wiki rewrites (auto mode denied a `sed -i` relink). Fix: relink at the epic close, a scripted relink tool to allow-list, auto-mode guidance, and `Write(path)` rules corrected to `Edit(path)` (status: resolved 2026-10-02 — field test pending)
- [[Parallel builder and tester revert each other's edits]] — the dispatcher ran builder and tester at once; the tester restored a pre-run copy of a source file and silently undid the builder's edit. Fixed only in one service's local workers. Fix: sequential dispatch on overlapping files, undo-own-edit + `git diff` restore in the generic workers, an upstream route in distill (status: resolved 2026-10-02)

## Architecture

How the plugin is built, as-built at 1.1.0. Full catalog: [[architecture/_index]].

- [[Plugin architecture overview]] — one folder as plugin, vault and repo; the six layers and the path a request takes through them (status: active)
- [[Skills and routing]] — the 20 skills in three families, triggers, what each dispatches (status: active)
- [[Shared references]] — the 61 reference documents other skills and workers read; the BA and shift-left method libraries (status: active)
- [[Workers and the dispatch pipeline]] — the 15 subagents, the per-story pipeline, the rules every worker follows (status: active)
- [[Hooks and host adapters]] — manifests and hooks for Claude Code, Cursor, Copilot; the vault-side guard hooks (status: active)
- [[Scripts]] — the 15 Python scripts and the installer, who runs each (status: active)
- [[Evals]] — 25 plugin eval cases, fixtures, graders, what is not covered yet (status: active)
- [[Use cases and modes]] — the nine things the plugin is used for, lightest to heaviest (status: active)
- [[Release and upstream flow]] — from a vault's lesson to a question page, a fix, a version, a closed entry (status: active)

---

## Concepts

- [[Knowledge Management in AI-Enabled SDLCs]]: seven kinds of knowledge by lifetime and writer; the capability and the change as the reader's entry; what it says about the plugin's wiki (Source: [[github-docs-copilot-memory-and-instructions]], [[openspec-concepts]], [[github-gh-aw-repository-knowledge-layout]])
- [[Forward-Deployed Engineering Engagement Stages]]: a six-stage common denominator; what each vendor publishes and what it does not (Source: [[openai-what-fde-means]], [[posthog-fde-engagement-lifecycle]], [[umbrex-fde-playbook-lifecycle-and-timeline]])
- [[Palantir Forward-Deployed Engagement Stages]]: the published financial phases against the commonly quoted delivery sequence; no exit criteria published (Source: [[palantir-10k-fy2020-business-model]])
- [[Anthropic Deployment Phases and Partner Certification]]: a four-phase rollout for administrators, four certifications, partner tiers; no engagement stages (Source: [[claude-enterprise-administrator-guide]], [[four-role-based-claude-certifications]])
- [[Agentic SDLC Stages in Published Practice]]: seven models, one spine, two shared human gates, the maturity ladders (Source: [[redhat-agentic-sdlc-core-concepts]], [[gitlab-ai-native-maturity-ladder]])
- [[Project Qualification Gate for Coding Agents]]: a 13-item checklist assembled from a risk profile and a vendor's agent guidance (Source: [[nist-ai-600-1-generative-ai-profile]], [[aws-well-architected-agentic-ai-lens]])
- [[Grouped Wiki Tree for Human Readers]]: flat by type against a grouped tree; the feature page as the entry; private records beside shared registers (Source: [[nngroup-flat-vs-deep-hierarchies]])
- [[Context Engineering for Coding Agents]] — discipline of curating optimal tokens for LLM coding agents; hybrid upfront-plus-JIT model (status: developing)
- [[AGENTS.md]] — cross-vendor convention for in-repo agent context; 60K+ projects, Linux Foundation steward (status: current)
- [[Repo Map]] — Aider's tree-sitter + PageRank pattern for compressed structural codebase summaries (status: current)
- [[Contextual Retrieval]] — Anthropic's RAG technique that prepends generated context to chunks; 35-67% failure-rate reduction (status: current)
- [[Project Profile]] — claude-mem design for a calibration artifact informed by 2026-05-09 research (status: developing)
- [[Rule Generation from Chat]] — pattern of converting validated chat into persistent rules; pioneered by Cursor (status: developing)
- [[Generator-Evaluator Pattern]] — trust-boundary architecture: split agent that produces from agent that judges (status: current)
- [[Feedback Loop for Project Profile]] — design synthesis for the feedback half of /project-profile (status: developing)
- [[Project Profile Skill Suite]] — end-to-end design: 5 skills + 3 subagents + 1 hook; implementation sequence (status: developing)
- [[Product Management Layer Skill]] — "Gate 0" governance skill above shift-left: intake/approval registry, vendor lifecycle, buy-vs-build, compliance scoping, shelfware (status: implemented)
- [[maintenance-triggers]] — when to run which skill/command; the answer to "what should I update?" (status: current)
- [[graphify-integration]] — design of the structural code-graph layer; option C, Jaccard preservation, labels.json gotcha (status: current)
- [[LLM Wiki Pattern]] — the pattern for building persistent, compounding knowledge bases using LLMs (status: mature)
- [[Skills Field Eval 2026-10]] — three operator sessions (Claude Code + Copilot) evaluated against K1–K9: confirms the model, handoff, records and marathon patterns; 14 new findings, led by a broken SessionStart prompt hook, "implement it" bypassing `/adlc`, and the compose-only verifier (status: developing)
- [[Hot Cache]] — ~500-word session context file, updated after every ingest and session (status: mature)
- [[Compounding Knowledge]] — why wiki knowledge grows more valuable over time, unlike RAG (status: mature)
- [[cherry-picks]] — prioritized feature backlog from ecosystem research; 13 features to add to claude-obsidian (status: current)
- [[SDLC Wiki Concerns]] — design pattern for serving SDLC roles (DevOps, QA, security, design, writing) via base mode + opt-in concerns (status: evergreen)
- [[Spec-Kit and claude-mem]] — comparison with GitHub spec-kit; recommend coexistence over integration; BA-without-code-access angle (status: evergreen)
- [[Wiki Sharing Patterns]] — three sub-problems for team adoption: multi-role access, multi-service structure, wiki location; options awaiting field feedback before defaults change (status: developing)
- [[Recursive Language Models]] — inference strategy: long context as a REPL variable the model greps/chunks/recurses over; sidesteps context rot (status: developing)
- [[Context Rot]] — model accuracy degrades as context grows even within the window; the motivation for RLM and tight-context habits (status: current)
- [[RLM-Optimized Wiki Querying]] — design: apply RLM (grep-first + bounded recursion over the wiki filesystem) to wiki-query for large ADLC vaults (status: developing)
- [[Graphify Relative Paths]] — design+impl: store project-root-relative source_file in committed graph artifacts so the project is portable across team members (status: implemented)
- [[Domain-Specific Agents]] — composition over inheritance for agents: small complete agents under a coordinator, minimal per-agent context; >80% token-efficiency claim (status: developing)
- [[Multi-Agent Communication Taxonomy]] — five primitives: delegation, creator-verifier, direct communication, negotiation, broadcast; missions composes four (status: current)
- [[Validation Contract]] — correctness written at planning time before any code; assertion coverage accounted across features; validated behaviorally by adversarial validators (status: current)
- [[Structured Handoff]] — schema-shaped worker report (done / undone / commands + exit codes / issues / procedure compliance); progress blocks on unresolved issues (status: current)
- [[ADLC Field Review Findings]] — production two-wiki ADLC review: pipeline ships but inverts (code-first + BA catch-up), handoff-seam costs, duplication rates, operator-set efficiency (status: mature)
- [[Grilling Session]] — alignment-first relentless interview (one question at a time + recommended answer) until a shared design concept exists; precedes any plan/PRD (status: current)
- [[Ralph Wiggum Loop]] — AFK implementation loop: fresh context per iteration over an issue backlog, sentinel-terminated, Docker-sandboxed; Sandcastle parallel version (status: current)
- [[Vertical Slices for Agent Tasks]] — tracer-bullet issue decomposition; Kanban DAG of independently grabbable all-layer slices enables parallel agents (status: current)
- [[Deep Modules]] — Ousterhout's small-interface/big-functionality modules as agent enablement; feedback-loop quality is the ceiling on agent output (status: current)
- [[Plan-Driven Research Loop]] — autoresearch v2: persisted plan artifact, question-driven loop, subagent per question, stuck rule, budgets; adapted from OpenManus source (status: implemented)
- [[Harness Engineering]] — Agent = Model + Harness: owning the scaffolding around the model (rules, tools, sandboxes, orchestration, hooks, observability); most agent failures are configuration failures (status: current)
- [[Agentic Orchestration Levels]] — operator's four-level adoption ladder (chat session → assisted editing → conductor with harness → orchestrator / Mode ADLC); a ladder prescribes harness investment where a spectrum only describes practice (status: draft)

- [[Open Knowledge Format]] — Google's markdown + YAML interchange format for agent knowledge; v0.2 (2026-06) in a new canonical repo; reference visualizer = one-file graph viewer, not a wiki UI (status: developing)
- [[Vault Publishing Topologies]] — publishers split by trigger: rebuild-from-repo (agent commits go live) vs push-from-app vs live-render (status: developing)
- [[Obsidian Vault Portability]] — portability tiers 0–3, three build rules, Confluence-expectation map for rendering a vault outside Obsidian (status: developing)
- [[One-Way Publish vs Round-Trip Wiki Sync]] — sub-modes, the lowering-step spec (wikilinks, callouts, `_index.md`), decision tree for a git-canonical wiki (status: developing)
- [[Cross-Repo Wiki Access]] — how an agent in another repo reaches the vault (add-dir, additionalDirectories, submodule / subtree / sibling clone); which conventions break on each GitHub surface (status: developing)
- [[Software Lifecycle Inputs and Handoffs]] — the stable inputs (product, design, development, QA, DevOps, facilitation), what each produces and consumes, the four handoffs; no framework names a deploy owner (status: draft)
- [[Knowledge Layer and Work Tracker Split]] — pages for what stays true, items for what moves through states, linked by id both ways; epic and sprint as independent fields (status: draft)
- [[Lifecycle Artifacts and Decision Levels]] — one record type per stage; ADRs for costly-to-reverse choices only; four decision levels; conventions, tool selections, setup and briefs are not decisions (status: draft)
- [[Project Within a Larger System]] — C4 context and landscape, Team Topologies interaction modes, a Backstage-style catalog descriptor, bounded contexts and a context map (status: draft)
- [[Shared Remote Collaboration for Agent Teams]] — a worktree per agent, PRs with CODEOWNERS for docs, single-writer shared files, layered secret defences, what joining adds (status: draft)
- [[Delivery Metrics and Their Data Sources]] — the five DORA measures, flow metrics and SPACE; which data git gives and which the work item must carry (status: draft)
- [[Agentic Lifecycle Methods Compared]] — AI-DLC, Spec Kit, Kiro, BMAD and Anthropic guidance on workers, human gates, approval records and bookkeeping; none has a spike step (status: draft)
- [[Gates as Checkpoints Without Documents]] — Cooper's shape: deliverables in, criteria applied, one decision line out; the Definition of Done as the in-sprint form (status: draft)
- [[Disciplines Bodies of Knowledge and Boundaries]] — BABOK, TOGAF, ISO 42010, SEI ADD and the others per input; the analyst owns requirements, the architect adds drivers and scenarios (status: draft)
---

## Entities

- [[SpaceX Super Intelligence Partner Network]]: partner network launched 2026-10-22; names a Forward Deployed Engineer accreditation whose phases are not public
- [[ETH Zurich AGENTbench Team]] — Gloaguen, Mündler, Müller, Raychev, Vechev; only rigorous empirical evaluation of AGENTS.md (status: current)
- [[Aider]] — open-source AI pair-programmer; originator of tree-sitter + PageRank repo-map (status: current)
- [[Andrej Karpathy]] — AI researcher, creator of the LLM Wiki pattern, former Tesla AI director (status: developing)
- [[Ar9av-obsidian-wiki]] — multi-agent compatible LLM Wiki plugin; delta tracking manifest (status: current)
- [[Nexus-claudesidian-mcp]] — native Obsidian plugin + MCP bridge; workspace memory, task management (status: current)
- [[ballred-obsidian-claude-pkm]] — goal cascade PKM; auto-commit hooks, /adopt command (status: current)
- [[rvk7895-llm-knowledge-bases]] — 3-depth query system, Marp slides, parallel deep research (status: current)
- [[kepano-obsidian-skills]] — official skills from Obsidian creator; defuddle, obsidian-bases (status: current)
- [[Claudian-YishenTu]] — native Obsidian plugin embedding Claude Code; plan mode, @mention (status: current)
- [[Alex L. Zhang]] — MIT CSAIL; lead author of Recursive Language Models (status: current)
- [[Justin Schroeder]] — StandardAgents engineer; domain-specific-agents advocate; Dmux, ArrowJS (status: current)
- [[StandardAgents]] — stealth startup building a domain-specific-agent ecosystem; tracks token prices (status: developing)
- [[Orlov]] — Ukrainian-language YouTube educator on AI tooling; popularized Wiki LLM + graphify (status: current)
- [[Factory]] — AI dev-tools company; missions system for multi-day autonomous delivery; agents called droids (status: current)
- [[Luke Alvoeiro]] — leads core agent harness at Factory; started Goose at Block; "droid whispering" (status: current)
- [[Matt Pocock]] — developer educator (Total TypeScript, AI Hero); grilling → PRD → vertical-slice Kanban → Ralph loop workflow; author of Sandcastle (status: current)
- [[OpenManus]] — MetaGPT team's open agent framework; pattern source for autoresearch v2; rejected as claude-mem runtime (status: current)
- [[Claude Agent SDK]] — Anthropic's agent-with-a-computer runtime; chosen for the future headless claude-mem branch (status: current)
- [[Google ADK]] — Google's multi-agent framework; not chosen for headless branch; MCP interop path instead (status: current)

- [[Quartz]] — Obsidian-native static-site generator (jackyzha0); v5.0.0 2026-06-11, MIT; explorer + breadcrumbs + search + backlinks + graph out of the box; builds from the repo on push
---

## Sources

- [[spec-kit-workflows-overview]]: 2026-12 | GitHub (github/spec-kit) | workflows as data: steps, control flow, review gates, resumable runs
- [[claude-code-plugin-components-and-skill-visibility]]: 2026-12-19 | Anthropic documentation, read by a helper agent | skill visibility fields, plugin subagent fields, hook events, plugin paths
- [[github-docs-copilot-memory-and-instructions]]: 2026-12 | GitHub Docs | agent memory: two types, citations checked at use, expiry, one writer; instructions at three levels
- [[openspec-concepts]]: 2026-12 | OpenSpec maintainers | specs by capability as the source of truth, a folder per change, deltas merged at archive
- [[github-gh-aw-repository-knowledge-layout]]: 2026-12-19 | GitHub (github/gh-aw) | a short routed instruction file, numbered two-part decision records, three memory stores by lifetime
- [[cca-professional-practitioner-guide]]: 2026-12 | community author, from Anthropic's documentation | the professional architect certification: life cycle, feasibility verdict, guardrails outside the model, hooks as enforcement
- [[github-fde-and-agentic-sdlc-repositories]]: 2026-12-19 | GitHub search pass | a seven-stage method with sign-offs, a twelve-factor statement, forward-deployed courses
- [[anthropic-forward-deployed-engineer-posting]]: removed 2026-06-18 | Anthropic (mirror) | forward-deployed engineer role, no stages
- [[aws-well-architected-agentic-ai-lens]]: 2026-06-10 | AWS | agentic AI lens: scope, least privilege, tiered oversight, audit
- [[claude-enterprise-administrator-guide]]: fetched 2026-12-19 | Anthropic | four-phase enterprise rollout for administrators
- [[four-role-based-claude-certifications]]: 2026-07-23 | Anthropic | four role-based certifications and partner tiers
- [[gitlab-ai-native-maturity-ladder]]: fetched 2026-12-19 | GitLab | six-step maturity ladder with a condition per step
- [[howtoai-grok-partner-network]]: fetched 2026-12-19 | secondary explainer | what the partner network publishes and what it does not
- [[insight-partners-how-four-companies-run-fde-motions]]: 2026-07-27 | Insight Partners | panel recap, no stage model
- [[microsoft-ai-led-sdlc-azure-github]]: 2026-02-05 | one Microsoft author | a demonstration, not an official method
- [[multi-agent-memory-architecture-perspective-2026]]: 2026 | arXiv position paper (abstract) | private and shared memory layers
- [[nist-ai-600-1-generative-ai-profile]]: 2024-07 | NIST | generative AI profile: go or no-go, inventory, oversight roles, stop criteria
- [[nngroup-flat-vs-deep-hierarchies]]: 2013-11-10 | Nielsen Norman Group | flat against deep hierarchies
- [[openai-what-fde-means]]: 2026-10-22 | OpenAI | an order of work without named stages
- [[owasp-top-10-agentic-applications-announcement]]: 2025-12-09 | OWASP | the ten agentic risks, no mitigations read
- [[palantir-10k-fy2020-business-model]]: fiscal 2020 | Palantir | annual report: Acquire, Expand, Scale as a financial classification
- [[palantir-aip-bootcamp-flyer-2024]]: 2024 | Palantir | bootcamp flyer: one to five days, three parts
- [[posthog-fde-engagement-lifecycle]]: fetched 2026-12-19 | PostHog handbook | five named stages with a trigger each
- [[pragmatic-engineer-forward-deployed-engineers]]: 2025-08-12 | The Pragmatic Engineer | the forward-deployed engineer role and its origin
- [[redhat-agentic-sdlc-core-concepts]]: 2026-07-27 | Red Hat | plan, build, verify, ship; intent approval and final review
- [[spacexsi-partner-network-announcement]]: 2026-10-22 | SpaceX Super Intelligence | partner network launch naming an FDE accreditation
- [[spacexsi-transformation-partner-program]]: fetched 2026-12-19 | SpaceX Super Intelligence | partner path and tiers
- [[umbrex-fde-playbook-lifecycle-and-timeline]]: fetched 2026-12-19 | Umbrex | five-part timeline; Week 0 settles access, success and exit criteria
- [[wiki-tree-structure-search-pass]]: 2026-12-19 | search summaries only | Diataxis, arc42, requirement hierarchies
- [[zenml-openai-fde-interview-summary]]: 2025 | secondhand summary | evals, pilot length and adoption gates in one engagement
- [[agents-md-spec]] — 2025-08 | Agentic AI Foundation | the official AGENTS.md spec
- [[evaluating-agents-md-eth]] — 2026-02-12 | Gloaguen et al., ETH Zurich | the only rigorous empirical evaluation
- [[aider-repo-map]] — 2023-10-22 | Paul Gauthier (Aider) | canonical reference for tree-sitter repo-map
- [[anthropic-context-engineering]] — Anthropic Engineering | principles + Claude Code's hybrid model
- [[anthropic-contextual-retrieval]] — 2024-09 | Anthropic | strongest published retrieval numbers (35-67%)
- [[racg-survey-2025]] — Tao, Qin, Liu | comprehensive landscape survey of repo-level RACG
- [[cursor-generate-rules]] — 2025-04-15 | Cursor v0.49 | /Generate Cursor Rules feature
- [[aider-conventions]] — Aider docs | strict-human-authorship CONVENTIONS.md baseline
- [[reflexion-paper]] — 2023 | Shinn et al. | foundational Actor/Evaluator/Self-Reflection paper
- [[sdlc-team-documentation-research]] — 2026-05-09 | web-search synthesis | DevOps/SRE + QA + Backstage TechDocs sources informing the concerns design
- [[spec-kit-research]] — 2026-05-10 | web-research synthesis | github/spec-kit toolkit, methodology, BA fit; informs the Spec-Kit and claude-mem comparison
- [[wiki-sharing-research]] — 2026-05-10 | web-research synthesis | Obsidian sharing tools (Sync, Relay, Publish), docs-as-code topologies, Backstage TechDocs cross-team patterns
- [[anthropic-harness-design]] — 2026 | Anthropic Engineering | generator-evaluator separation as trust-boundary
- [[claude-obsidian-ecosystem-research]] — 2026-04-08 | web research across 16+ repos | 8 wiki pages created
- [[rlm-paper-arxiv]] — 2025-12-31 | Zhang, Kraska, Khattab (MIT CSAIL) | the RLM paper (arXiv 2512.24601)
- [[rlm-blog-zhang]] — 2025-10 | Alex L. Zhang | informal primary writeup with mechanics
- [[rlm-github-repo]] — alexzhang13/rlm | reference implementation (REPL backends, rlm_query)
- [[rlm-reproduction-overthink]] — 2026 | reproduction (arXiv 2603.02615) | confirms mechanism, flags over-recursion
- [[campbell-after-ai-hype]] — 2026-06-18 | Richard Campbell, NDC keynote | post-hype landscape; agentic-PR loop validated, LLM-judge failure case, vendor volatility
- [[yt-schroeder-domain-specific-agents]] — 2026-06-29 | Justin Schroeder (StandardAgents), AI Engineer | domain-specific agents; composition over inheritance; 2027 = multi-agent orchestration
- [[orlov-rag-wiki-llm-graphify]] — 2026-06-27 | Orlov (YouTube, uk) | three waves of agent memory: RAG → Wiki LLM → graphify; chunk-as-assertion heuristic; auto-transcript caveats
- [[yt-alvoeiro-multi-agent-architecture]] — 2026-05-06 | Luke Alvoeiro (Factory), AI Engineer | five multi-agent primitives; missions: validation contracts, structured handoffs, serial execution, per-role models; 16-day runs
- [[yt-pocock-ai-coding-workflow]] — 2026-04-24 | Matt Pocock @ AI Engineer | full workflow: grilling → PRD → vertical-slice Kanban → AFK Ralph loop → TDD → fresh-context review → manual QA; deep modules; doc rot
- [[openmanus-repo]] — 2025 | FoundationAgents (MetaGPT team) | PlanningFlow statuses, is_stuck(), max_steps, MCP both directions; semi-dormant since 2025-04
- [[agent-sdk-comparisons-2026]] — 2026 | aggregated comparison articles | Claude Agent SDK vs Google ADK; medium confidence
- [[vibe-coding-new-sdlc-day1]] — 2026-05 | Osmani, Saboo, Kartakis (Google) | Day-1 course whitepaper: vibe→agentic spectrum, harness engineering, factory model, tests-vs-evals, CapEx/OpEx economics, adoption checklists
- [[claude-ai-native-sdlc-playbook]] — 2026-08-21 | Louis Claxton (Anthropic Applied AI) | six-stage AI-native SDLC as a loop; committed-artifact chain (intent → spec → plan → diff → PR findings → incident); skills advisory / hooks deterministic; Stage 6 closes the loop via deterministic detection
- [[okf-spec-and-reference-repo]] — 2026-06 | GoogleCloudPlatform/open-knowledge-format | OKF v0.2 spec + `reference_agent visualize`; `knowledge-catalog/okf` is a frozen snapshot
- [[google-cloud-okf-announcement]] — 2026-06-12 | McVeety, Hormati (Google Cloud) | OKF launch post; Knowledge Catalog as the hosted, IAM-gated, agent-facing consumer
- [[obsidian-static-publishers-comparison]] — 2026-09-03 | web synthesis | Quartz vs Flowershow vs Digital Garden vs Perlite vs Obsidian Publish; repo-triggered vs app-pushed
- [[obsidian-vault-site-generators]] — 2026-09-03 | web synthesis | MkDocs + obsidian-bridge, Docusaurus, Starlight + starlight-obsidian, Hugo; 10-item rewrite list for this vault shape
- [[git-backed-wiki-platforms-comparison]] — 2026-09-03 | web synthesis | Docmost, Outline, Wiki.js, BookStack, GitBook, TechDocs, Confluence routes; one-way vs round-trip; dialect-survival table
- [[kovetskiy-mark-readme]] — 2026 | kovetskiy/mark README | one-way markdown → Confluence sync; GitHub alerts converted, wikilinks unsupported; slow cadence
- [[github-docs-markdown-wikis-pages]] — 2026-09-03 | GitHub Docs | repo markdown rendering (frontmatter table, 5 alert types, no wikilinks), repository Wiki (`[[Page]]` by title, flat namespace, CI-fillable), Pages (Jekyll drops `_`/dot files; private only on Enterprise Cloud)
- [[claude-code-large-codebases-docs]] — 2026-09-03 | Claude Code Docs | `--add-dir` (per-session, loads skills) vs `permissions.additionalDirectories` (committable, no skills) vs sparse worktrees (same repo only)
- [[scrum-guide-2020]] — 2020-11 | Schwaber and Sutherland | the three accountabilities, the Definition of Done, Sprint Review as the loop back to product
- [[shape-up-basecamp]] — 2019 | Ryan Singer, Basecamp | shaping, betting, six-week cycles; from search excerpts, medium confidence
- [[atlassian-what-is-an-epic]] — undated | Atlassian | epic as a body of work across sprints; linking pages to work items
- [[backlog-md-readme]] — undated | MrLesk and contributors | one Markdown file per task in the repo, boards as views
- [[nygard-documenting-architecture-decisions]] — 2011-11-15 | Michael Nygard | the ADR form: context, decision, status, consequences
- [[madr-markdown-decision-records]] — 2024-09-17 | MADR project | MADR 4.0.0; considered options mandatory
- [[backstage-system-model]] — undated | Backstage project | Component, API, Resource, System, Domain, Group, User
- [[fowler-bounded-context]] — 2014-01-15 | Martin Fowler | bounded contexts and context maps
- [[claude-code-common-workflows-worktrees]] — fetched 2026-11-08 | Anthropic | parallel sessions with worktrees
- [[github-code-owners-and-push-protection]] — fetched 2026-11-08 | GitHub | CODEOWNERS, required review, push protection and bypass
- [[dora-metrics-guide]] — 2026-01-05 | Nathen Harvey, DORA | the five DORA measures and their definitions
- [[getdx-flow-metrics]] — 2025-09-09 | DX after Mik Kersten | flow time, velocity, efficiency, load, distribution
- [[aws-ai-dlc-workflows]] — 2025-11-29 | AWS DevOps blog, awslabs | AI-DLC phases, gates, state file and audit log
- [[anthropic-building-effective-agents]] — 2024-12-19 | Anthropic | workflows against agents; orchestrator-workers; checkpoints
- [[cooper-stage-gate-systems-1990]] — 1990 | Robert G. Cooper | stage-gate: deliverables, criteria, go / kill / hold / recycle; via a mirror
- [[team-topologies-key-concepts]] — undated | Team Topologies | the four team types and three interaction modes, from the authors' site
- [[safe-product-management]] — 2024-10-15 | Scaled Agile | what SAFe Product Management owns
- [[raci-responsibility-assignment-matrix]] — undated | search results | the four letters and the one-A rule; no primary
- [[obsidian-bases-help]] — undated | Obsidian | Bases: views over notes by properties, a built-in Kanban view
- [[writethedocs-docs-as-code]] — undated | Write the Docs | docs as code defined
- [[atlassian-link-confluence-page-to-work-item]] — undated | Atlassian | two-way links between pages and work items
- [[productplan-product-requirements-document]] — undated | ProductPlan | what a PRD contains and leaves to engineering
- [[google-sre-book-introduction-playbooks]] — 2016 | Beyer and others, Google | playbooks give roughly 3x better time to repair
- [[backstage-descriptor-format]] — undated | Backstage project | owner required; system, domain, dependsOn, providesApis fields
- [[redhat-golden-paths]] — undated | Red Hat | golden paths and platform teams, one vendor explainer
- [[contextmapper-context-map]] — undated | Context Mapper project | context-map relationship types
- [[claude-code-settings-files-and-precedence]] — fetched 2026-11-08 | Anthropic | user, project and local settings files; precedence
- [[claude-code-worktrees-page]] — fetched 2026-11-08 | Anthropic | worktree paths, sharing, cleanup
- [[gitleaks-readme]] — fetched 2026-11-08 | Gitleaks maintainers | pre-commit setup, allowlists, a hook can be skipped
- [[dora-2025-ai-assisted-report]] — 2025-09-23 | DORA | the 2025 report landing page; archetypes replace tiers (medium)
- [[space-developer-productivity]] — 2021-02 | Forsgren and others | the SPACE record; no single metric suffices
- [[atlassian-control-chart]] — undated | Atlassian | cycle time and lead time follow the statuses the team selects
- [[kiro-specs-docs]] — fetched 2026-11-08 | Kiro (AWS) | requirements, design, tasks; approval between them
- [[bmad-method-docs]] — fetched 2026-11-08 | BMad Code organization | the delivery loop; planning pages unread (low)
- [[aws-ai-dlc-phases-and-stages]] — fetched 2026-11-08 | AWS Labs | stages, gates and what the audit log records
- [[sei-attribute-driven-design-method-collection]] — 2006-10-31 | SEI, Carnegie Mellon | ADD inputs and steps

---

## Questions

Full catalog, including the resolved plugin fixes above: [[questions/_index]].

- [[Housekeeping plan after the version 3 release]]: eight packages to bring the references, helper scripts and leftovers into line with version 3, fourteen gaps in version 3 itself, the operator's rulings of 2026-12-19, and a test that keeps what version 3 dropped from coming back (status: open)
- [[References that still describe the version 1 layout]]: the inventory of 68 reference files by who loaded them; 13 deleted and the rest brought to version 3 (status: resolved)
- [[Govern skill gaps against the skill it replaced]]: what `govern` lost against the old product-management skill, a fix through four fields on a decision record, five decisions taken at their defaults, built into 3.0.0 (status: resolved)
- [[ADLC v3 implementation plan]]: ten work packages from the four defects to the release; where a session with no memory of the design starts (status: open)
- [[ADLC v3 spec - the adlc folder, schemas and command]]: the plugin's folder in a vault, the committed and local split, JSON examples for the profile, readiness, run, fact and index, the `adlc` subcommands (status: draft)
- [[ADLC v3 spec - wiki layout, capability pages and deltas]]: the tree, the capability page with requirements as sections, the change folder, the requirement delta and its merge, links by id, what the reader does (status: draft)
- [[ADLC v3 spec - workflows]]: the workflow format and the four workflows: delivery, discovery, manual, research (status: draft)
- [[ADLC v3 spec - plugin structure, skills, workers and hooks]]: twelve operator skills, the technical skills, eight workers, the hooks, prompt budgets, where each 1.3.2 script goes (status: draft)
- [[Reader work for ADLC v3]]: nine stories for the reader's own backlog so that it presents a version 3 vault, each with the file it reads and the command to check it against (status: open)
- [[Upstream ledgers reviewed on 2026-12-19]]: every open report in two vaults' ledgers against 1.3.2, the four defects with the files to change, the occurrence rows grouped (status: open)
- [[Research FDE governance and wiki structure]]: 2026-12-19 synthesis: forward-deployed stage models, the agentic life cycle's shared gates, a qualification gate, a grouped wiki tree (status: developing)
- [[Proposed architecture for project scaffolding and rule enforcement]]: two vaults' ledgers and operator profiles reviewed; a delivery profile at scaffold, stages, a project-local workspace, a readiness gate, checks in place of prose, smaller prompts (status: open, proposed)
- [[Research Pre-computed Context for Coding Agents]] — 2026-05-09 synthesis: what to pre-compute for coding agents (status: developing)
- [[Research Feedback-Driven Project Profile]] — 2026-05-09 synthesis: how engineer feedback should update AGENTS.md (status: developing)
- [[How does the LLM Wiki pattern work]] — how the pattern works and why it outperforms RAG at human scale (status: developing)
- [[Research Recursive Language Models]] — 2026-06-28 synthesis: RLM mechanics, results, limits, and the wiki-query/structure application for ADLC (status: developing)
- [[Research OpenManus for claude-mem]] — 2026-07-08 synthesis: reject OpenManus as runtime, adopt its planning patterns; SDK for headless branch, MCP for interop (status: developing)
- [[Research Sharing the Wiki with People]] — 2026-09-03 synthesis: how to share the git-canonical vault with people (OKF preview is a PoC; Quartz v5 for Confluence-like nav; CI-mirrored GitHub Wiki as the free-private fallback; one-way Confluence publish; round-trip only if UI editing is required) (status: developing)
- [[Research How work is organized]] — 2026-11-08 synthesis: the operating model around the delivery loop (inputs, two layers, decision levels, one remote, measurement, governance) and the twelve case-study findings mapped to it; the gaps in adlc as built (status: developing)

---

## Comparisons

Catalog: [[comparisons/_index]].

- [[JetBrains MCP server vs Serena for code navigation]] — measured on the same code; the IDE server's precision needs the IDE running, Serena is headless with file overviews and symbol edits; both stay `code-nav` options (status: current)
- [[Wiki vs RAG]] — when to use a wiki knowledge base versus RAG; verdict: wiki wins at <1000 pages
- [[claude-obsidian-ecosystem-research]] — feature matrix of 16+ Claude+Obsidian projects; where claude-obsidian wins and gaps
- [[AI-Native SDLC Playbook vs ADLC]] — same lifecycle, different substrate; vocabulary map for explaining ADLC; gaps: Stage 6 trigger layer, evals-on-config-change, per-service review policy page

---

## Domains

<!-- Add domain entries here after scaffold -->

---

