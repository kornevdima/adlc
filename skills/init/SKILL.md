---
name: init
description: Set up a project for ADLC: scaffold the vault, fill the delivery profile, verify the gate commands and get a readiness verdict. Use when starting ADLC in a project, adding a service, or when a run will not start because the project is not ready.
---

# Init: set up and qualify a project

The outcome is a vault with a delivery profile that says what the project is, gate commands that were each run once, and a written verdict on whether an epic may start.

## Steps

1. **Scaffold.** In the project's root: `adlc init`. It creates `.adlc/`, the wiki tree and the ignore line, and keeps whatever is already there.
2. **The rules file.** If the project has no `AGENTS.md`, write one from `${CLAUDE_PLUGIN_ROOT}/templates/AGENTS.md`. If it has one, add the route table and keep the project's own rules.
3. **What a person answers.** Ask the operator, one question at a time, outcome first, for what no file can say: the phase the project is in, how much is handed to agents, the risk tier and what the project touches, who is accountable for the outcome, the baseline and the target, who decides at the contract gate and the commit gate, what halts a run and who to tell, and what an agent may read and write in each environment. Set each answer: `adlc profile set <path> <value>`.
4. **What a script measures.** For each service, run `scan-config` on its folder. It returns the path, the layers, the gate commands and the test globs as `adlc profile set` pairs. Run them with `--by measured`.
5. **The tools the project names.** Its reader, its code navigation and whether it keeps a code graph go in `toolset`; a design system's folder and the design tool go in `design`. Leave out what the project does not have.
6. **Commands kept for the operator.** Ask which commands only a person runs (a deploy, a push to the main branch, a secret rotation) and set them as `access.<environment>.operator_commands`. A hook refuses them from then on.
7. **Verify the gates.** `adlc profile verify-gates` runs every gate command once in its service folder and stamps the ones that exit 0. A command that fails is fixed or removed; it is never stamped by hand.
8. **Permissions.** Offer the allow and deny lines in `${CLAUDE_PLUGIN_ROOT}/references/permissions.md` for the project's settings file. The operator adds them.
9. **The verdict.** `adlc profile validate`, then `adlc ready --epic <id>` for the first epic. Read the gaps to the operator. A `yes-if` starts only after they accept it: `adlc ready --epic <id> --accept "<their name>"`.

## Rules

- Nothing under `.adlc/` is edited by hand. Every value goes through `adlc profile set`.
- A value you could not learn is left unset. `adlc ready` then names it as a gap, which is the truth.
- A gate command taken from a CI file is a hint: CI files go stale. It counts once `verify-gates` has run it.
- Adding a service later is steps 4 and 7 for that service.

## Report

What is set, what is still a gap and who owns it, which gate commands are verified, and the verdict line.
