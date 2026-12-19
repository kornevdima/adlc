---
type: synthesis
title: "Upstream ledgers reviewed on 2026-12-19"
created: 2026-12-19
updated: 2026-12-19
tags:
  - adlc
  - upstream
  - review
  - v3
status: open
upstream: [vault-a/UP-011, vault-a/UP-025, vault-a/UP-026, vault-a/UP-027, vault-a/UP-028, vault-a/UP-029, vault-a/UP-030, vault-a/UP-031, vault-a/UP-032, vault-g/UP-001, vault-g/UP-002]
related:
  - "[[Proposed architecture for project scaffolding and rule enforcement]]"
  - "[[ADLC v3 implementation plan]]"
  - "[[Upstream channel from vaults to the plugin]]"
  - "[[Workers and the dispatch pipeline]]"
  - "[[Scripts]]"
---

# Upstream ledgers reviewed on 2026-12-19

**What this page is.** The detail of the review that opened the version 3 work: every open report in two co-located vaults' ledgers, checked against the plugin's text and scripts at 1.3.2. The architecture that answers them is [[Proposed architecture for project scaffolding and rule enforcement]]; the work is in [[ADLC v3 implementation plan]]. The same content sits in the plugin's local `.raw/upstream/` folder, which is not committed, so this page is the shared copy.

**Outcome:** nothing open in either ledger had reached the plugin. One vault had 9 open entries and about 40 open occurrence rows; the other had 2 entries and 7 rows. Nothing was replayed in a run: the plugin's files were read, and two checker findings were reproduced on a test page.

**The second vault's key.** Its ledger uses the key `vault-a`, already held by the first. It is listed here as `vault-g` and should re-key before anything is exported.

## Open entries

| Key | Report | State in 1.3.2 |
|---|---|---|
| vault-a/UP-011 | Visual defects at edges, gaps and mid-transition escape a verifier that pins colours and states | Open by the operator's choice (not ratified). The design review covers part of it when the toolset names a design tool |
| vault-a/UP-025 | A read-back a worker was refused is reported as open although the dispatcher holds a read-only tool that can run it | Open. Only "a queued build is PENDING, not FAIL" is in the deploy worker |
| vault-a/UP-026 | A command the permission check refused is retried in another form or handed to the dispatcher to run | Open. No worker or dispatcher rule names a refused command. Seen again after the entry was written |
| vault-a/UP-027 | A hand-back names a record that was never written, or is a placeholder | Half. An empty or placeholder hand-back goes back to the worker. Nobody checks that a named record exists, and the close-out does not stop on a failed commit |
| vault-a/UP-028 | The reviewer and the census edit app code to prove a test bites | Open, and the plugin contradicts itself (see the defects below) |
| vault-a/UP-029 | The footprint check flags test helper and fixture folders, byte-identical rewrites and a parallel builder's paths | Open. Globs match at any depth, so the monorepo case is fixed. The rest still exits 1. Seen again after the entry was written |
| vault-a/UP-030 | Every verifier's browser rows fail when another session holds the one browser profile on the machine | Open. No profile check in the verifier, no per-session profile in the recommended configuration |
| vault-a/UP-031 | A contract drops the shared component the spec names, and a hand-styled copy ships | Open in the contract and reviewer rules. The design worker covers it only when a design tool is configured |
| vault-a/UP-032 | The dispatcher's re-verify mutation lands on the wrong line, or on no line | Half. The step says to prefer a line-addressed edit. It does not print the line before and after, or fail when the line did not change |
| vault-g/UP-001 | The writing checker reports a dash or a curly quote inside the target of a wikilink to a page whose file name contains one. The finding can never be cleared | Open. Reproduced |
| vault-g/UP-002 | The title-case rule reports a top heading that is a product's proper name | Half. A top heading equal to the file name is skipped. One equal to the frontmatter title but not the file name is still reported. Reproduced |

## Four defects that are wrong under any design

These do not wait for version 3. All four are fixed in 1.3.3, uncommitted on branch `v3`; the rows are in `skills/adlc/references/upstream-shipped.md`. Each item says what was wrong and what the fix is.

1. **Worker rules contradict each other on editing app code.** `agents/feature-tester.md` says never to modify app code, not even for a moment. `agents/feature-reviewer.md`, `agents/feature-verifier.md` and `agents/devops.md` carry a rule "Undo your own temporary edits" whose example is a mutation made to prove a test bites, which permits the edit. `agents/scope-analyst.md` has no rule. Fix: one rule for every worker but the builder (no edit to app code to prove anything; name the mutation and the dispatcher runs it at re-verify), and for the census "measure by reading and by running the suites as they are". Fixed: the reviewer, the verifier, the deploy worker and the scope analyst carry that rule; the tester's own rule already said it.
2. **The footprint check's false positives.** `skills/adlc/scripts/build_snapshot.py`: the default test globs are `*.test.*`, `*.spec.*`, `*.itest.*`, `tests/**` and `e2e/**`, so `__test-helpers__` and `__fixtures__` folders count as app files; a file rewritten with identical content is a violation whatever it is; there is no way to name a parallel builder's paths; and there is no `diff` command, so a reviewer handed a snapshot ref sees the code wiki as deletions. Fixed: the two folders are test files by default; an identical rewrite is a violation only for app source (a code file by extension, or `--source-globs`) and a note otherwise; `--builder-paths`; a `diff` command. What counts as app source is this fix's own choice, not something a vault reported.
3. **The writing checker.** `skills/technical-writer/scripts/tells_check.py`: the dash and curly-quote rules run over the target part of a wikilink; the title-case rule skips a top heading equal to the file name and not one equal to the page's `title`. Fixed: both rules.
4. **A key shared by two vaults.** The second vault re-keys its ledger; `skills/adlc/references/upstream-shipped.md` gets the alias row when a fix ships for it. Done: the row for the first of its two reports names the alias. The vault still has to re-key.

## Occurrence rows of the first vault, grouped

**Already in the plugin (about 14 rows, can be closed in the ledger):** check a port before starting a server; never restart a container the worker did not start; run end-to-end tests only through the service's wrapper environment; clean up only the worker's own fixtures; a DOM test environment cannot see CSS; an unreproduced defect gets a reproduction request; the BA worker reports renames; an exit code counts only from a command that ended; no container inspection that prints environment; the repeats of the code-wiki footprint exemption.

**Rule shipped, behaviour repeated (7 rows):** a worker still listed as running after its hand-back; a green report without the gate that covers the change, once because the dispatcher's own packet waived it; a measurement that could not see the property; a ruling question framed in mechanisms (twice); an unsourced premise in a report; the readers of a moved source, when a member is added to a registry; a message key checked in the catalogue and not at the component that reads it. This group is the evidence that prose rules do not hold.

**Second occurrence reached (3):** search the end-to-end folder for pins on what a change touches before reporting "no pin"; a snapshot diff command that includes untracked files and leaves out the code wiki; the env guard matching data as well as commands, with no sanctioned way to check that a container runs the image just built.

**Open, one occurrence each (about 15):** a service with no end-to-end layer and no runnable app; two services sharing one end-to-end stack; a story about a vendored or generated artifact scoped from prose and not from the pin; no tester round after a fix round that changes behaviour; a mutation undone with a whole-file checkout that dropped uncommitted work; a production order with a step that depends on a later push; no walk of the service's documented pre-deploy acts; working records with local paths committed to a public repository; a worker freeing machine resources on an environment fault; a worker inventing a cap or truncation the user sees; moved files silently shrinking source-scanning tests; a security pin on configuration and not on output; a test awaiting a global before it exists; a data-dependent skip branch never run on a fresh database; the deploy worker without the vault's cloud read tools.

**Not plugin matters (3):** one host permission-classifier row and two bookkeeping rows.

## Occurrence rows of the second vault

| Row | State in 1.3.2 |
|---|---|
| The recommended `ask` on bare `rm` prompts the operator on every worker clean-up of its own probe files in the system temp folder. An `ask` rule beats any allow | Open. `skills/wiki/references/permissions.md` still recommends it. Version 3 answers it with the workspace and a clean-up script |
| A builder ran an infrastructure formatter without its check flag, which rewrote files it had not touched, then compared counts and not file names | Open |
| A verifier copied a service tree with its tool cache folders into the scratch area and filled the disk | Open. Version 3: the workspace script copies without cache folders |
| The profile scanner proposed gate commands taken from a dead CI file; they were accepted without being run | Open. `agents/mechanical-scanner-subagent.md` tells the scanner to prefer CI commands. Version 3: a gate command is marked unverified until it is run once |
| Nothing says which model a bulk writing worker runs on; twenty workers on the session's model hit the usage limit in minutes | Open. Version 3: the profile's `models` field |
| The 1.3 migration guide has no step for a vault whose gate documents live in the raw folder | Closed by version 3, which re-ingests and has no migration |
| Architecture pages needed in the product wiki for a vault read as one wiki | Version 3: the reader opens a change and its records as one thing |

## What the two operator profiles have in common

One profile has 274 correction rows (152 rulings, 34 data, 30 product, 20 instrument, 18 pacing, 10 meta, 10 delegation) and the other 40. The settings and the pacing, instrument and meta rows were read; the ruling rows were counted.

1. **Workspace friction:** a prompt on every clean-up, work lost in a session scratch area, changes built in a folder the operator did not look in, ports and containers held by another session.
2. **Access learned late:** production reachable through one console only, an account the operator cannot enter, cloud reads that work through one tool only, plans filed in the wrong place.
3. **Effort out of proportion:** two test workers for an hour, three repeat runs on a rename, a fix built against a guessed cause. One operator ratified "prune what is not first-release need" and "test gaps are ruled by impact".
4. **Asked before reading:** questions put to the operator that the code or a read-only command would have answered.

## Housekeeping found

- Both vaults' copies of the env-guard hook differ from the 1.3.2 script.
- The first vault's ledger records 1.0.9 as the last plugin version seen; the installed plugin was 1.3.0 and the repository 1.3.2.
