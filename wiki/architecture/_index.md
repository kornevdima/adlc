---
type: meta
title: "Architecture Index"
created: 2026-10-22
updated: 2026-12-19
tags:
  - meta
  - index
  - architecture
status: evergreen
related:
  - "[[index]]"
  - "[[Plugin architecture overview]]"
  - "[[architecture/_changelog]]"
---

# Architecture Index

Navigation: [[index]] | [[concepts/_index|Concepts]] | [[entities/_index|Entities]] | [[sources/_index|Sources]] | [[architecture/_changelog|Changelog]]

How the plugin is built at version 3.0.0: the parts, what each one owns, and how a request moves through them. These pages hold the as-built state. The reasoning is on [[Proposed architecture for project scaffolding and rule enforcement]], and the detail a builder needs is on the four `ADLC v3 spec` pages.

- [[Plugin architecture overview]]: the layers and the path a request takes through them (status: active)
- [[Skills and routing]]: the twelve skills a person runs and the sixteen only agents load (status: active)
- [[Workers and the dispatch pipeline]]: the eight workers, why each is separate, and what holds each to its role (status: active)
- [[Scripts]]: the `adlc` command, its subcommands, the check scripts and the schemas (status: active)
- [[Hooks and host adapters]]: the five hooks and what was learned about the host (status: active)
- [[Shared references]]: the method documents and templates, and which of them are stale (status: active)
- [[Evals]]: the thirteen cases and the fixtures (status: active)
- [[Use cases and modes]]: the delivery profile and the four workflows, which replace modes (status: active)
- [[Release and upstream flow]]: how a vault's lesson becomes a change and a version (status: active)

Changes to these pages are recorded in [[architecture/_changelog]].
