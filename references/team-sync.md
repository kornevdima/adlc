# A vault with more than one person

What changes when a second person works in a vault, and the one script that sets it up. The plugin is built for one operator per run; these are the few rules that keep two people from colliding.

## What is shared and what is not

The table says where each kind of state lives and whether git carries it.

| State | Where | Committed |
|---|---|---|
| The wiki: product pages, capability pages, changes, decisions, sources, the log | `wiki/` | Yes |
| What the project is: phase, autonomy, services, gates, who decides at each gate | `.adlc/profile.json` | Yes |
| A project's own workflow edits | `.adlc/workflows/` | Yes |
| Runs, the index, facts, the readiness verdict, exports, spike logs, corrections | `.adlc/local/` | No: each machine has its own |
| Client material | `.raw/` | The vault's choice; treat it as sensitive either way |

Two consequences. A run started on one machine cannot be seen or resumed on another. And the index is rebuilt from the pages on every machine, so nothing derived is ever merged.

## Rules

1. **Pull first.** Pull the vault and each service you will touch before you start a run.
2. **One run per story, one person per epic at a time.** Say in the team's channel which story you take; `adlc run list` shows only this machine.
3. **Two stories on one requirement.** Each story carries the hash of the requirement text it was written against. When the second one merges, the merge stops and says the text has moved; rewrite that story's change against the current text.
4. **Close before you push.** The `close` skill writes the log entry and checks nothing is left running.
5. **Who decides is in the profile.** `review.contract`, `review.commit` and `review.release` name who rules at each gate. A command kept for the operator is in the profile's `access` and is refused by a hook.

## The log

`wiki/meta/log.md` is the one page every session writes: one entry at the top at each close. `adlc init` writes a `.gitattributes` that merges it by union, so two people's entries both survive a merge.

## The script

```bash
sh <plugin>/bin/setup-team.sh <vault>
```

It writes, when absent, a `CONTRIBUTING.md` with the rules above and a pre-commit hook that runs `gitleaks protect --staged`. It never overwrites a file and installs nothing: gitleaks is the operator's install, and the hook warns until it is there. Branch protection on the main branch is set in the hosting service by the operator.

## Not covered

Path ownership (a `CODEOWNERS` file) is not generated: version 3 has no record of which role owns which folder. Write one by hand if the hosting service should enforce it.
