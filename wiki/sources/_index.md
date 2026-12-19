---
type: meta
title: "Sources Index"
updated: 2026-12-19
tags:
  - meta
  - index
  - source
status: evergreen
related:
  - "[[index]]"
  - "[[log]]"
  - "[[entities/_index]]"
  - "[[Andrej Karpathy]]"
---

# Sources Index

Navigation: [[index]] | [[concepts/_index|Concepts]] | [[entities/_index|Entities]]

All source pages — summaries of ingested documents, transcripts, articles, and data.

---

## Transcripts

- [[yt-pocock-ai-coding-workflow]] — 2026-04-24 | Matt Pocock @ AI Engineer | full AI coding workflow: grilling → PRD → vertical-slice Kanban → AFK Ralph loop → TDD → fresh-context review → manual QA
- [[campbell-after-ai-hype]] — 2026-06-18 | Richard Campbell, NDC 2026 keynote | skeptic's AI landscape assessment: trough of disillusionment, agentic coding as the first real product, GPT-5 LLM-judge failure, vendor churn
- [[yt-schroeder-domain-specific-agents]] — 2026-06-29 | Justin Schroeder (StandardAgents), AI Engineer | domain-specific agents: composition over inheritance
- [[yt-alvoeiro-multi-agent-architecture]] — 2026-05-06 | Luke Alvoeiro (Factory), AI Engineer | five multi-agent primitives; missions: validation contracts, structured handoffs, serial execution, per-role models
- [[orlov-rag-wiki-llm-graphify]] — 2026-06-27 | Orlov (YouTube, uk) | three waves of agent memory: RAG → Wiki LLM → graphify; auto-transcript, figures low-confidence

---

## Articles

- [[agent-sdk-comparisons-2026]] — 2026 | Composio, TURION.AI, Morph, Sau Sheong (aggregated) | Claude Agent SDK vs Google ADK landscape; medium confidence (vendor-adjacent blogs)
- [[claude-ai-native-sdlc-playbook]] — 2026-08-21 | Louis Claxton (Anthropic Applied AI) | the AI-native SDLC playbook: six stages as a loop, committed-artifact chain, governance + leading/lagging indicators per play, Stage 6 closing the loop; filed as the external vocabulary for ADLC
- [[google-cloud-okf-announcement]] — 2026-06-12 | McVeety, Hormati (Google Cloud) | OKF launch post; Knowledge Catalog is the hosted, IAM-gated, agent-facing consumer
- [[obsidian-static-publishers-comparison]] — 2026-09-03 | web synthesis | five Obsidian publishers; split by publish trigger (repo-rebuild vs app-push vs live-render)
- [[obsidian-vault-site-generators]] — 2026-09-03 | web synthesis | MkDocs / Docusaurus / Starlight / Hugo Obsidian bridges; rewrite cost for this vault shape
- [[git-backed-wiki-platforms-comparison]] — 2026-09-03 | web synthesis | git-fed team wikis + Confluence routes; one-way vs round-trip; dialect survival
- [[github-docs-markdown-wikis-pages]] — 2026-09-03 | GitHub Docs | markdown rendering, repository Wiki, Pages as vault-sharing surfaces
- [[claude-code-large-codebases-docs]] — 2026-09-03 | Claude Code Docs | additional directories, add-dir, sparse worktrees for cross-repo access

- [[fowler-bounded-context]] — 2014-01-15 | Martin Fowler | bounded context and context map
- [[nygard-documenting-architecture-decisions]] — 2011-11-15 | Michael Nygard | the original ADR post
- [[shape-up-basecamp]] — 2019 | Ryan Singer, Basecamp | Shape Up, from search excerpts
- [[getdx-flow-metrics]] — 2025-09-09 | DX after Mik Kersten | the five flow metrics
- [[aws-ai-dlc-workflows]] — 2025-11-29 | AWS DevOps blog | AI-DLC open-sourced workflows
- [[anthropic-building-effective-agents]] — 2024-12-19 | Anthropic | building effective agents
- [[raci-responsibility-assignment-matrix]] — undated | search results | RACI
- [[writethedocs-docs-as-code]] — undated | Write the Docs | docs as code
- [[productplan-product-requirements-document]] — undated | ProductPlan | the PRD
- [[redhat-golden-paths]] — undated | Red Hat | golden paths
- [[dora-2025-ai-assisted-report]] — 2025-09-23 | DORA | the 2025 report page
---

## Code Repositories

- [[openmanus-repo]] — 2025 | FoundationAgents (MetaGPT team) | PlanningFlow per-step statuses, is_stuck(), max_steps, MCP both directions; semi-dormant since 2025-04
- [[okf-spec-and-reference-repo]] — 2026-06 | GoogleCloudPlatform/open-knowledge-format | OKF v0.2 spec + reference visualizer; the knowledge-catalog copy is frozen
- [[kovetskiy-mark-readme]] — 2026 | kovetskiy/mark | one-way markdown → Confluence publisher README

- [[backlog-md-readme]] — undated | MrLesk and contributors | Backlog.md, a Markdown-native task manager in the repo
---

## Papers

- [[vibe-coding-new-sdlc-day1]] — 2026-05 | Osmani, Saboo, Kartakis (Google) | Day 1, vibe-coding course | syntax→intent thesis; vibe/structured/agentic spectrum; Agent = Model + Harness; factory model; CapEx/OpEx economics; eval-not-demo checklists

- [[cooper-stage-gate-systems-1990]] — 1990 | Robert G. Cooper | Stage-Gate systems; read via a third-party mirror
- [[google-sre-book-introduction-playbooks]] — 2016 | Beyer and others, Google | SRE book Introduction
- [[space-developer-productivity]] — 2021-02 | Forsgren and others | SPACE, via the Microsoft Research record
- [[sei-attribute-driven-design-method-collection]] — 2006-10-31 | SEI | Attribute-Driven Design
---

## Documentation and standards

- [[scrum-guide-2020]] — 2020-11 | Schwaber and Sutherland | the Scrum Guide: accountabilities, events, artifacts, Definition of Done
- [[atlassian-what-is-an-epic]] — undated | Atlassian | epic, sprint and board definitions; linking pages to work items
- [[madr-markdown-decision-records]] — 2024-09-17 | MADR project | MADR 4.0.0 template and rules
- [[backstage-system-model]] — undated | Backstage project | the software catalog system model
- [[claude-code-common-workflows-worktrees]] — fetched 2026-11-08 | Anthropic | parallel Claude Code sessions with git worktrees
- [[github-code-owners-and-push-protection]] — fetched 2026-11-08 | GitHub | code owners, required review, push protection
- [[dora-metrics-guide]] — 2026-01-05 | Nathen Harvey, DORA | the five DORA measures

- [[team-topologies-key-concepts]] — undated | Team Topologies | team types and interaction modes
- [[safe-product-management]] — 2024-10-15 | Scaled Agile | the Product Management role page
- [[obsidian-bases-help]] — undated | Obsidian | Bases, with a Kanban view
- [[atlassian-link-confluence-page-to-work-item]] — undated | Atlassian | page-to-work-item links
- [[atlassian-control-chart]] — undated | Atlassian | the control chart, cycle and lead time
- [[backstage-descriptor-format]] — undated | Backstage project | the catalog descriptor format
- [[contextmapper-context-map]] — undated | Context Mapper project | context maps
- [[claude-code-settings-files-and-precedence]] — fetched 2026-11-08 | Anthropic | settings files and precedence
- [[claude-code-worktrees-page]] — fetched 2026-11-08 | Anthropic | worktrees
- [[gitleaks-readme]] — fetched 2026-11-08 | Gitleaks maintainers | secret scanning hook
- [[kiro-specs-docs]] — fetched 2026-11-08 | Kiro (AWS) | specs
- [[bmad-method-docs]] — fetched 2026-11-08 | BMad Code organization | the method docs home
- [[aws-ai-dlc-phases-and-stages]] — fetched 2026-11-08 | AWS Labs | AI-DLC phases and stages
## Forward-deployed engineering, governance and wiki structure (2026-12-19)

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
- [[cca-professional-practitioner-guide]]: 2026-12 | community author, from Anthropic's documentation | the professional architect certification: life cycle, feasibility verdict, guardrails outside the model, hooks as enforcement
- [[github-fde-and-agentic-sdlc-repositories]]: 2026-12-19 | GitHub search pass | a seven-stage method with sign-offs, a twelve-factor statement, forward-deployed courses- [[github-docs-copilot-memory-and-instructions]]: 2026-12 | GitHub Docs | agent memory: two types, citations checked at use, expiry, one writer; instructions at three levels
- [[openspec-concepts]]: 2026-12 | OpenSpec maintainers | specs by capability as the source of truth, a folder per change, deltas merged at archive
- [[github-gh-aw-repository-knowledge-layout]]: 2026-12-19 | GitHub (github/gh-aw) | a short routed instruction file, numbered two-part decision records, three memory stores by lifetime- [[spec-kit-workflows-overview]]: 2026-12 | GitHub (github/spec-kit) | workflows as data: steps, control flow, review gates, resumable runs
- [[claude-code-plugin-components-and-skill-visibility]]: 2026-12-19 | Anthropic documentation, read by a helper agent | skill visibility fields, plugin subagent fields, hook events, plugin paths
---

## Add new sources here after each ingest.
