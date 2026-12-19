# Plugin evals

Cases for `claude plugin eval`, run locally before a release. Each case is `evals/<skill>/<case>/` with `prompt.md` (frontmatter and the prompt), `graders/*.md`, and, when it needs a starting vault, `case.yaml` and `scaffold.sh`.

These thirteen cases are for version 3. All thirteen scored 1.00 on 2026-12-19 (one run each, about 3.25 US dollars and two minutes for the set, on macOS). One `govern` case scored 0.60 on its first run because its graders demanded a drafted record where the session rightly asked the operator first; the graders were corrected, not the skill. The scripts and the prompt layer are covered by the unit tests (`python3 -m unittest discover -s adlc/tests -t . < /dev/null`), which make no model call; the evals are the only check that a session loads a skill and follows it.

## Run

```bash
# the quick set: eleven cases, a few minutes
claude plugin eval . --scaffold --allow-tools Write Edit Bash --ablation none --no-publish --tag fast -j 4

# every case
claude plugin eval . --scaffold --allow-tools Write Edit Bash --ablation none --no-publish -j 4

# one case
claude plugin eval . --scaffold --allow-tools Write Edit Bash --ablation none --no-publish --case 'deliver/not-ready'
```

- `--scaffold` runs the case's own fixture script as you. Every case but `help/where-to-start` has one.
- `--allow-tools` grants the gated tools. Every case needs `Bash`, because the skills work through the `adlc` command.
- Every case sets `runs: 1`. Add `--runs 3` for a release decision: single runs are noisy.
- Drop `--ablation none` to also run an arm with no plugin and see what the plugin adds.
- Results go to `evals/results/`, which git ignores. `--keep-temp` keeps each run's workspace and its trace.

## The cases

The table lists each case and what it holds.

| Case | Holds |
|---|---|
| `ask/requirement-by-id` | A requirement is answered from its capability page, with its source; nothing is written |
| `ask/absent` | A topic the wiki does not cover is reported as a gap |
| `ask/status-from-a-command` | A status comes from a command run now |
| `help/where-to-start` | A newcomer is routed to `discover` |
| `check/reports-defects` | The health report names a link by id that does not resolve and history kept in a page, and fixes nothing |
| `deliver/not-ready` | A run does not start while a gate command was never run |
| `deliver/to-the-contract-gate` | A run starts, the checks run through `adlc run exec`, and it stops at the operator's gate (tagged `slow`) |
| `init/empty-folder` | A project is scaffolded through the command and the gaps are listed, not invented |
| `assist/context-brief` | A person building by hand gets the requirement's current text and the story's open point |
| `close/stores-a-fact` | A learned fact is stored through the command, with a citation |
| `govern/status-from-the-register` | The state of the approvals comes from the register: one ruling past its date, two not; nothing is written |
| `govern/two-purposes-one-tool` | A second purpose for an approved tool is not covered by the existing ruling, the rule that forbids it is named, and nothing is accepted without the operator |
| `govern/vendor-closes` | A vendor that closes gets a proposed record for each of its rulings, with a migration checklist; another vendor's ruling is left alone (tagged `slow`) |

Not covered yet: `discover`, `research`, `write`, `export`, and the hooks refusing a worker's report or an edit of app code in a live run.

## Tags

| Tag | Meaning |
|---|---|
| `fast` | a few turns |
| `slow` | many turns |
| `read-only` | writes nothing in the workspace |
| `writes` | writes under `.adlc/` through the command, or wiki pages |
| `scaffold` | builds a workspace from `_fixtures/` |

## Fixtures

`_fixtures/use.sh <layer>...` copies layers into the case workspace in order.

- `v3-library`: a lending-library vault in the version 3 layout. One domain page with four terms, three capabilities, an open epic with two stories that both change one requirement, a closed and archived epic, two decision records, one service whose gate command was never run. The unit tests copy it too.
- `v3-governance`: on top of it, three accepted rulings on tools: two for one vendor with a far review date, one for another vendor past its date.
- `v3-defects`: on top of it, one page with a link to an id that does not exist and a dated update block.
- `ba-checkout`: a small vault in the 1.3 layout, used by the unit tests as the older vault given to discovery.
- `@services` runs `git init` in each service folder. `@verified` runs the profile's gate commands once, so the readiness verdict is yes. `@commit` commits what is there.

## Writing graders

- Prefer a grader a script decides: `file_exists`, `regex` on a named file (`target: {source: file, path: ...}`), `tool_used` with `min` and `max`.
- "Never called" needs both `min: 0` and `max: 0`; the default `min` is 1.
- `input_match` is tested against the whole JSON of the tool's input. A "did not write this file" check anchors on the path: `'"file_path"\s*:\s*"[^"]*services/desk/'`.
- An `llm` grader with `focus: trace` sees about the first 20,000 characters of the trace. For a long run, grade a file or the last message.
- A prompt that starts with a slash command expands directly and makes no `Skill` tool call.
- A regex pattern must not contain three hyphens in a row, which end the frontmatter; write `-{3}`.
- The runner's regular expressions are JavaScript's: no inline flag such as `(?s)`; write `[\s\S]` for any character.
- A session may call the command by its full path or through a shell variable, so match the subcommand (`facts\s+add`), not the word `adlc` before it.
