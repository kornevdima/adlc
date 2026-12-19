# <project name>: instructions for agents

This project is run with ADLC. Its knowledge is in `wiki/`, its settings are in `.adlc/profile.json`, and work on a story follows a workflow. Read this file; load the rest only when a task needs it.

## Rules that always apply

1. **Read before you ask.** What the wiki, the code or a read-only command answers is not put to a person.
2. **A status comes from a command run now:** `adlc run status`, `adlc index board`. Never from memory or from an older summary.
3. **Only the `adlc` command writes under `.adlc/`.** Scratch files go in the story's workspace: `adlc work path <story>`.
4. **No env file is read and no command prints resolved configuration.** Variable names come from `.env.example` or the compose file.
5. **A refused command stays refused.** Do not try it in another form. Say what it leaves undone.
6. **A page says what is true now.** Why something changed is on the story that changed it.
7. **A requirement changes through a story.** Its text on a capability page is rewritten only when a story's changes are merged.
8. **A link to anything with an id is the id alone:** `[[FR-101]]`. `adlc index resolve <id>` says where it lives.
9. **What a person decides is put to them as one question,** opening with the outcome the decision changes.
10. **Leave nothing running** that you started, and never stop what you did not start.
11. **A defect found outside a run becomes a story:** `kind: bug`, in its epic's folder, with an id from `adlc index next US`, once its cause was read or reproduced. It is built like any story.

<!-- The project's own rules go here, one line each. Keep this file under 8 KB. -->

## Which skill for which task

The table routes a task to the skill that holds its method. Load the skill; do not work from memory of it.

| The task | Skill |
|---|---|
| Set up the project, add a service, fix a readiness gap | `init` |
| Turn sources into capability pages and a backlog | `discover` |
| Build, review, verify and commit a story | `deliver` |
| Support a person building a story by hand | `assist` |
| Answer a question from the wiki and the code | `ask` |
| Write or translate a document for a reader | `write` |
| Research a topic | `research` |
| End a session | `close` |
| Export a page as an office document | `export` |
| Rule on a tool or a vendor | `govern` |
| Check the wiki's health | `check` |
| Where to start | `help` |

## Where things are

- **What the project is:** `adlc profile show`. The services, their gate commands, what an agent may read and write in each environment, the ports to use.
- **What the product does:** `wiki/capabilities/`, one page per thing a user can do.
- **What is in flight:** `adlc index board`, and `wiki/changes/<epic>/`.
- **What was decided:** `wiki/decisions/`.
- **Each service's own rules:** the `AGENTS.md` in its folder. They say how and where code is written there.
