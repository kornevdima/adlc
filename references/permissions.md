# Permissions for an ADLC project

The lines to put in the project's `.claude/settings.json` so that routine work runs without a prompt and what must not happen is refused. The `init` skill offers them; the operator adds them.

Principle: allow routine work inside the project, ask on what is hard to undo, deny what is destructive or reaches outside. A deny rule beats an ask rule, and an ask rule beats an allow rule, so a destructive pattern goes in `deny` or `ask` and is never covered by a broad allow.

## What the plugin's hooks already hold

These need no line in the settings file. The hooks ship with the plugin and refuse the call with the reason:

- a read of an env file, and a command that prints resolved configuration;
- a command the profile keeps for the operator (`access.<environment>.operator_commands`);
- a write under `.adlc/` that is not the `adlc` command's;
- `rm` inside a worker, and an edit of app code by a worker that is not the builder;
- a worker's report that is not complete.

Keep the deny lines for env files below as well. A deny rule is checked before a hook runs, and two controls are better than one for a secret.

## The lines

Replace `<VAULT_PATH>` with the project root. Remove the patterns the project does not use, and add the project's own test and build commands to `allow`.

```json
{
  "permissions": {
    "allow": [
      "Read(//<VAULT_PATH>/**)",
      "Edit(//<VAULT_PATH>/**)",
      "Bash(adlc:*)",
      "Bash(git status:*)",
      "Bash(git diff:*)",
      "Bash(git log:*)",
      "Bash(git show:*)",
      "Bash(git add:*)",
      "Bash(git commit:*)",
      "Bash(git switch:*)",
      "Bash(git checkout -b:*)",
      "Bash(git worktree:*)",
      "Bash(rg:*)",
      "Bash(grep:*)",
      "Bash(ls:*)",
      "Bash(find:*)",
      "Bash(cat:*)",
      "Bash(jq:*)",
      "Bash(npm run:*)",
      "Bash(npm test:*)",
      "Bash(npx:*)",
      "Bash(docker compose ps:*)",
      "Bash(docker compose up -d:*)",
      "Bash(docker compose logs:*)"
    ],
    "ask": [
      "Bash(rm:*)",
      "Bash(git push:*)",
      "Bash(git reset:*)",
      "Bash(git rebase:*)",
      "Bash(git checkout -- :*)",
      "Bash(git restore:*)",
      "Bash(docker compose down:*)",
      "Bash(npm install:*)",
      "Bash(pip install:*)"
    ],
    "deny": [
      "Read(//<VAULT_PATH>/**/.env)",
      "Read(//<VAULT_PATH>/**/.env.*)",
      "Edit(//<VAULT_PATH>/**/.env)",
      "Edit(//<VAULT_PATH>/**/.env.*)",
      "Bash(docker compose config:*)",
      "Bash(docker inspect:*)",
      "Bash(printenv:*)",
      "Bash(git push --force:*)",
      "Bash(git push -f:*)",
      "Bash(git clean:*)",
      "Bash(sudo:*)",
      "Bash(curl * | sh:*)",
      "Bash(rm -rf /:*)",
      "Bash(rm -rf ~:*)"
    ]
  }
}
```

## Why each group is there

- **`Bash(adlc:*)`.** Every script of the plugin is behind this one command. It writes only under `.adlc/`, to the wiki pages a subcommand names, and to `refs/adlc/` in a service's repository. `adlc work clean` refuses any path outside the workspace, which is why workers can clean up without `rm`.
- **`rm` on ask.** A worker never calls it. In the main session it asks, so a person sees each deletion.
- **Pushes on ask.** A push reaches other people. If the project keeps pushes for the operator altogether, name `git push` under `access.<environment>.operator_commands` in the profile, and the hook refuses it.
- **Env files denied.** Variable names come from `.env.example` or the compose file. Whether a value is set is checked with `test -n "$VAR"`.
- **Installs on ask.** A new dependency is a decision.

## What stays a person's call

No rule here approves an action that cannot be undone or that reaches someone outside: a deploy, a migration on shared data, a message sent, a secret rotated. Those are named in the profile's `review` and `access` fields and decided at a gate.

## Auto mode

Auto mode decides each call with a classifier and does not replace these lines. The deny list still refuses, and the hooks still run. An action the classifier refuses is not retried in another form.
