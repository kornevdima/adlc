---
type: flow
title: "Release and upstream flow"
path: "references/upstream-shipped.md"
created: 2026-10-22
updated: 2026-12-19
tags:
  - architecture
  - flow
  - release
status: active
related:
  - "[[Plugin architecture overview]]"
  - "[[Upstream channel from vaults to the plugin]]"
  - "[[Upstream ledgers reviewed on 2026-12-19]]"
  - "[[Evals]]"
---

# Release and upstream flow

How a lesson from a vault becomes a change in the plugin and a version.

## From a vault to the plugin

1. A vault keeps an upstream ledger, `wiki/meta/adlc-upstream.md`, in the form `references/adlc-upstream.md` gives. The `close` skill adds to it when a defect of the plugin itself shows.
2. A report reaches this repository by hand, into `.raw/upstream/`, which git ignores here, or as an issue titled `[upstream]`.
3. Each report is filed as a page under `wiki/questions/` with `upstream: [<vault key>/UP-nnn]`, redacted at filing: no tracker ids, page names, line numbers, commit hashes, addresses, source paths, product names or a vault's folder name. `python3 adlc/checks/upstream_redact_check.py --names "<the vault's names>" <files>` checks it.
4. A release that ships a fix adds a row to `references/upstream-shipped.md`. A vault reads that file from the installed plugin to close its entries.

## Release steps

1. `python3 -m unittest discover -s adlc/tests -t . < /dev/null`
2. `python3 adlc/checks/budgets.py` and `python3 adlc/checks/references_check.py`
3. The evals: `evals/README.md`.
4. The writing check and the redaction check on every changed page.
5. The version in the four manifests and in `adlc/__init__.py`.
6. The as-built pages in this folder, with a row in the changelog.
7. The operator reads the diff and commits. No co-author trailer; this repository's own git identity.

## Versions

- **1.3.3** is the last release for a vault in the version 1 layout.
- **3.0.0** is designed clean: no migration and no compatibility layer. A vault moves by scaffolding a new one and running discovery with the old vault as a source; `references/moving-to-v3.md` has the steps.

## What version 3 closes

Six of the reports reviewed on [[Upstream ledgers reviewed on 2026-12-19]] have a row at 3.0.0 in `references/upstream-shipped.md`. Three of the six are held by a check, one of them in part; three are held by text only, and the rows say which.
