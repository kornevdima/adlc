---
name: help
description: Where to start with ADLC and which skill does what. Use when someone asks how this works, what to run next, or what a term means.
---

# Help: where to start

ADLC keeps a project's knowledge in a wiki and builds stories from it with agents, under checks. A person runs twelve skills. Everything else is loaded by those.

The table lists what each skill is for.

| You want to | Run |
|---|---|
| Set up a project, or find out why a run will not start | `init` |
| Turn documents and notes into a backlog | `discover` |
| Have stories built, reviewed, verified and committed | `deliver` |
| Build a story yourself, with the wiki's context and record | `assist` |
| Ask what the product does, what was decided, what is open | `ask` |
| Get a document written or translated for a reader | `write` |
| Research a topic and file what was found | `research` |
| End a session cleanly | `close` |
| Get an office document or a diagram from a page | `export` |
| Decide on a tool or a vendor before building on it | `govern` |
| Check the wiki's health | `check` |

## The words

- **Vault:** the project folder that holds `wiki/` and `.adlc/`.
- **Delivery profile:** `.adlc/profile.json`, what the project is. Read it with `adlc profile show`.
- **Capability page:** one page per thing a user can do, with its requirements as sections.
- **Change folder:** one folder per epic under `wiki/changes/`, with a folder per story.
- **Requirement change:** what a story adds, modifies, builds as written or removes. It is merged into the capability page when the story closes.
- **Run:** one pass of a workflow for a story. `adlc run status` says where it stands.
- **Gate:** a point where a person or a check decides.
- **Readiness verdict:** `adlc ready --epic <id>`: yes, yes if, or no, with each gap named.
- **Fact:** something learned, stored with where it comes from and a date to check it again.

## Where things are

- What is planned and in flight: `adlc index board`.
- Where an id lives: `adlc index resolve <id>`.
- Every command: `adlc --help`.

## When something refuses

A hook that refuses a command says why. It is a rule of the project, not a fault: do not look for another way to do the same thing, and ask the operator when the rule seems wrong for the case.
