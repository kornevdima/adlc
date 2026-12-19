# Engineering method: ub-mode

An optional engineering method for a vault: code is changed by the `ub-mode` skill by Robert C. Martin ([unclebob/ub-mode](https://github.com/unclebob/ub-mode), MIT), and every change is gated on three measuring tools from the same author. Nothing in the profile switches it on. A service uses it when its `AGENTS.md` says so and its gates in the profile run the tools.

ub-mode has three parts. Make it work: the failing test first, the smallest change, the data shape before the logic, checks at the boundary. Make it right: fix root causes, work in small verified units, test behaviour, and measure with the three tools. Practice: keep a log of actions and commit in small steps.

## The three tools

The table lists each tool and the gate this method sets for it.

| Tool | Measures | Gate |
|---|---|---|
| [crapper](https://github.com/unclebob/crapper) | complexity against test coverage, per function | every function below CRAP 10 |
| [dryer](https://github.com/unclebob/dryer) | structural duplication | no candidate at 0.8 or above |
| [mutator](https://github.com/unclebob/mutator) | mutation testing | no surviving mutant in the files the change touched |

dryer's help lists Clojure, Java, Go, TypeScript and Rust among its languages; check the other two tools' READMEs for a service in another language before choosing this method.

## Setting it up

```bash
sh <plugin>/bin/setup-ub-mode.sh <vault>
```

The script copies the skill, unchanged, into `<vault>/.claude/skills/ub-mode/` at a pinned commit; clones the three tools into `<vault>/tools/` at pinned commits, each with its own virtualenv; writes `<vault>/scripts/tool.sh`; and adds `/tools/` and `.metrics/` to `.gitignore`. It is safe to rerun and commits nothing. The upstream launchers expect the Unix virtualenv layout (`.venv/bin`), which Windows does not use; `scripts/tool.sh` finds the interpreter in either layout.

## The service's AGENTS.md and its gates

Add these two sections to each service's `AGENTS.md` by hand. The `builder` and the `reviewer` read that file, so the method is the same for both. Replace the test command with the service's own.

```markdown
## Commands

| Task | Command |
|---|---|
| Run the tests | `<the service's test command>` |
| CRAP scores | `sh ../../scripts/tool.sh crapper` |
| Duplication | `sh ../../scripts/tool.sh dryer` |
| Mutation testing | `sh ../../scripts/tool.sh mutator <changed package or folder>` |

## How we change code

Every change follows the `ub-mode` skill (`.claude/skills/ub-mode/SKILL.md` at the vault root): make it work test-first, then make it right with the three tools above. A change is done when:

1. the tests pass, and the new behaviour has a test that failed before the change;
2. every function scores below 10 in crapper;
3. dryer reports no candidate at 0.8 or above;
4. mutator leaves no surviving mutant in the files you touched.
```

The `../../scripts/tool.sh` path holds for a service two folders below the vault root, as in `services/<service>`. A service elsewhere calls the script by its absolute path.

Then make the tools gate commands of the service, so a run executes them itself and the readiness check knows they exist:

```bash
adlc profile set services.<service>.gates.crap '{"run": "sh ../../scripts/tool.sh crapper"}'
adlc profile set services.<service>.gates.duplication '{"run": "sh ../../scripts/tool.sh dryer"}'
adlc profile verify-gates --service <service>
```

Two limits, as built:

- **The mutation tool is not a profile gate.** A gate is one fixed command, and the mutation tool takes the folder the change touched. It stays a step of the definition of done that the builder runs and reports.
- **The extra gates run late.** The run's early check after the review executes only the gates named lint, typecheck and unit. The two above run when every gate of the service is executed again before the commit gate.

## Rules on top of the skill

ub-mode is copied unchanged. Three of its steps meet the plugin's rules, and the plugin's rule wins:

- **Push.** ub-mode ends with "push to the main line". In a vault, a push waits for the operator's word: `permissions.md` gates `git push`, and the profile keeps it among the operator's commands.
- **Glossary.** ub-mode keeps a glossary of domain terms. A term goes on the domain page it belongs to, in the product wiki.
- **Log of actions.** ub-mode reports a log of every action. A worker puts it in its report; a fact worth keeping is stored by the dispatcher with `adlc facts add`.

## In the delivery workflow

- The `builder` follows the skill and runs the four checks of the service's definition of done before it hands back. Its report names each gate with its exit code.
- The `reviewer` reads the service's `AGENTS.md`, so a change that skips the method is a finding.
- Before the commit gate the run executes every gate command of the service again, whatever the workers reported.
