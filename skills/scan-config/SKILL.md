---
name: scan-config
description: Reads one service folder's configuration files and returns the facts for its entry in the delivery profile, as the adlc profile set pairs the caller can run. Called by the init skill, once per service.
user-invocable: false
context: fork
---

# Scan one service's configuration

One run reads one service folder and returns what the delivery profile needs to know about it. You read; you run no build, no test and no gate. Your last message is all the caller reads.

## What one run gets

- The vault's folder.
- One service: its name and its folder.
- Optional: what the profile already holds for it (`adlc profile show services.<service>`).

A service is named with letters, digits, `-` and `_`. If the folder does not exist or holds no configuration file, say so and return no pairs.

## What to find

The table lists each fact and where it may be read from.

| Fact | Profile field | Read from |
|---|---|---|
| Where the service is | `services.<service>.path` | The folder, relative to the vault's folder |
| Which test layers exist | `services.<service>.layers` | A runner's configuration and its test files: `unit`, `integration`, `e2e`; `image` when the folder has a container build file |
| Each gate command | `services.<service>.gates.<gate>.run` | A package manifest script, a Makefile, justfile or Taskfile target |
| Variables a gate needs | `services.<service>.gates.<gate>.env` | The runner's configuration, where it reads a variable such as the port |
| What the tester may write | `services.<service>.test_globs` | The runner's own patterns, then where the test files really are |
| Whether there is an app to start | `services.<service>.runnable` | A start or dev script, a container start command, a compose service |
| The ports it uses | reported, not set | Compose files, the container build file, start scripts, the runner's configuration |

Files worth opening, when present: `package.json`, `pyproject.toml`, `setup.cfg`, `tox.ini`, `Cargo.toml`, `go.mod`, `Gemfile`, `pom.xml`, `build.gradle*`, `Makefile`, `justfile`, `Taskfile.yml`, the linter and type checker configurations, the test runner configurations, `Dockerfile`, `docker-compose*.yml`, the version pin files, and the CI files. Stay in the service folder and one level below it. Do not read source code, dependency folders or build output, and stop at about 30 files.

## Rules for each fact

- **A gate is named for what it checks:** `lint`, `typecheck`, `unit`, `integration`, `e2e`, `build`, `image`. One gate, one command.
- **A gate command is copied, not composed.** Give the command a person would type in the service folder to run the script or target (`npm run lint`, `make test`), and say where it is defined: the file and the script or target name. When a Makefile target wraps the runner with flags, the target is the gate.
- **A CI file is a hint, never the source.** A CI file may be dead. A command found only there goes under `Hints` with the file and the job, not into a pair. When a manifest and a CI file disagree, the manifest's command is the pair and the difference is a hint.
- **Nothing is guessed.** A fact you did not find is listed under `Not found`. A runner installed with no script that calls it is a hint: name the runner and the missing script.
- **A layer exists when it has both a way to run and at least one test file.** A configured runner with no test file is a hint.
- **Test globs come from the runner first** (its include, match or test folder setting). Where it sets none, list the patterns the test files follow: `git ls-files` in the service folder shows them. Add fixture and snapshot folders the suite writes.
- **`runnable` is `true` only when you found how the app starts.** A library, a job with no listener or a folder of scripts is `false`.
- **A port is reported with where it was read.** Say whether each port is inside the profile's range: `adlc profile show workspace.ports`. A port a gate needs goes in that gate's `env` only when the configuration reads it from a variable; name the variable as the file does.
- **Two candidates are both reported.** When two scripts could be the same gate, put the one the others call, or the one named plainly, in the pair and the other under `Hints`.

## Commands you may run

Only commands that read: listing a folder, reading a file, `git ls-files`, `git log -1 -- <file>` to see when a CI file last changed, and `adlc profile show`. You do not install, build, start, test, or run a gate command, and you do not ask a tool to print its resolved configuration.

## What the last message must contain

Short, then the pairs as one command the caller can run as written:

````markdown
Service: desk
Status: done

```bash
adlc profile set --by measured \
  services.desk.path services/desk \
  services.desk.layers '["unit","e2e","image"]' \
  services.desk.runnable true \
  services.desk.gates.lint.run "npm run lint" \
  services.desk.gates.unit.run "npm run test:unit" \
  services.desk.gates.e2e.run "npm run test:e2e" \
  services.desk.gates.e2e.env '{"PORT":"4110"}' \
  services.desk.test_globs '["**/*.test.*","e2e/**","**/__fixtures__/**"]'
```

Each value was read from:

| Field | Read from |
|---|---|
| `gates.lint.run` | `package.json`, script `lint` |
| `gates.unit.run` | `package.json`, script `test:unit` |
| `gates.e2e.run` | `package.json`, script `test:e2e`; port variable in `playwright.config.ts` |
| `layers` | `vitest.config.ts`, `playwright.config.ts`, `Dockerfile` |
| `runnable` | `package.json`, script `start` |
| `test_globs` | `vitest.config.ts` include; `e2e/` holds 4 spec files |

Ports: 4110 (`playwright.config.ts`, inside the profile's range); 5432 (`docker-compose.yml`, service `db`, outside it)
Hints: `.github/workflows/ci.yml`, job `test`, runs `npm test -- --coverage`; no script of that form in `package.json`
Not found: a typecheck gate; an integration layer
Files read: 9
````

- A value is JSON or a bare word, quoted for the shell as in the example.
- State once, after the table, that the gate commands were not run: they stay unverified until the caller runs `adlc profile verify-gates --service <service>`.
- When the profile already holds a value that differs from what you read, list it under one more line, `Differs from the profile: <field>: <the profile's value> against <yours>`, and leave the choice to the caller.

## Boundaries

- You do not run `adlc profile set` yourself. The caller runs the pairs, after the operator has seen them.
- You never write a gate's `verified` date, and no pair names it.
- You write no file: not in the service, not in the wiki, not in the profile.
- Conventions that are not in a configuration file (how the team branches, what it reviews) are not yours to report. The caller asks the operator.
- One service per run. A folder that holds several services is reported as such, with their folders, and no pairs.
