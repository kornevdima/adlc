#!/usr/bin/env sh
# setup-team.sh <vault>: the joining checklist for a vault that gains a second person
# (references/team-sync.md).
#
# Writes, when absent: CONTRIBUTING.md with the rules for working in a shared vault, and a
# pre-commit hook that runs `gitleaks protect --staged`. Never overwrites a file that exists;
# prints what it skipped. Installs nothing: gitleaks is the operator's install
# (https://github.com/gitleaks/gitleaks), and the hook says so when it is missing.
set -eu

VAULT="${1:-.}"
cd "$VAULT"
[ -f .adlc/profile.json ] || { echo "error: no .adlc/profile.json in $VAULT (run adlc init first)" >&2; exit 2; }
git rev-parse --git-dir >/dev/null 2>&1 || { echo "error: $VAULT is not a git repository (run git init first)" >&2; exit 2; }

if [ -f CONTRIBUTING.md ]; then
  echo "skip   CONTRIBUTING.md exists"
else
  cat > CONTRIBUTING.md <<'EOF'
# Contributing

How this vault is worked on by more than one person. The project's own rules are the lines of `AGENTS.md`; who decides at each gate is `review` in `.adlc/profile.json`.

## Working in a shared vault

- Pull the vault and each service you will touch before you start a run. `adlc run list` shows what is open on this machine; a run on another machine is not visible here, so say in the team's channel which story you take.
- One delivery run per story, and one person per epic at a time. Two stories that change the same requirement are caught when the second one merges: it stops and says the text it was written against has moved.
- Close a session with the `close` skill before you push, so the log has its entry and nothing is left running.

## Before a commit

- The pre-commit hook runs `gitleaks protect --staged`; a hit blocks the commit. `.raw/` holds client material, so check what you stage from it.
- Personal settings stay in `.claude/settings.local.json`, and everything under `.adlc/local/` stays on your machine. Neither is committed.

## Branch protection

Reviews required and no force push on the main branch is set in the hosting service by the operator; this repository cannot set it for you.
EOF
  echo "wrote  CONTRIBUTING.md"
fi

# Pre-commit hook: gitleaks on the staged changes.
HOOK="$(git rev-parse --git-path hooks)/pre-commit"
mkdir -p "$(dirname "$HOOK")"
if [ -f "$HOOK" ]; then
  echo "skip   $HOOK exists (add 'gitleaks protect --staged' to it by hand)"
else
  cat > "$HOOK" <<'EOF'
#!/usr/bin/env sh
# adlc setup-team.sh: secret scan on the staged changes before every commit.
if command -v gitleaks >/dev/null 2>&1; then
  gitleaks protect --staged --redact || { echo "pre-commit: gitleaks found a secret in the staged changes; remove it and commit again" >&2; exit 1; }
else
  echo "pre-commit: gitleaks is not installed; install it (https://github.com/gitleaks/gitleaks) so secrets are scanned before each commit" >&2
fi
EOF
  chmod +x "$HOOK"
  echo "wrote  $HOOK"
fi

command -v gitleaks >/dev/null 2>&1 && echo "ok     gitleaks $(gitleaks version 2>/dev/null | head -1)" \
  || echo "note   gitleaks is not on PATH; the hook warns until it is installed"
echo "next   set branch protection on the main branch in the hosting service (the operator's step)"
