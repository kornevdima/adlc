#!/bin/sh
# Add one service to a vault as a git worktree (references/service-worktrees.md): the service's
# code lives on its own branch of the vault's repository, checked out at services/<service>.
# Its code wiki is the wiki/ folder inside that checkout, as for any service.
#
# Usage: sh add-service-worktree.sh <vault> <service>
#
# - ignores /services/ on the main branch (appends to .gitignore when missing)
# - checks out branch <service> at services/<service>; creates it as an orphan branch when it
#   does not exist yet (git 2.42 or later), so the service's history never contains the vault
#
# Safe to rerun. Commits nothing: commit the .gitignore on the main branch and the first code
# on the service branch, separately. Works in Git Bash on Windows and in sh on Linux or macOS.
set -e
[ $# -eq 2 ] || { echo "usage: $0 <vault> <service>" >&2; exit 2; }
VAULT=$(CDPATH= cd -- "$1" && pwd)
SVC=$2
case "$SVC" in *[!a-z0-9-]*|"") echo "service name must be lowercase letters, digits and dashes: $SVC" >&2; exit 2 ;; esac
git -C "$VAULT" rev-parse --verify -q HEAD >/dev/null || { echo "$VAULT has no commit yet: run git init and commit what adlc init wrote first" >&2; exit 1; }

touch "$VAULT/.gitignore"
if ! grep -qxE '/?services/?' "$VAULT/.gitignore"; then
  printf '\n# code lives on its own branches, checked out here as worktrees\n/services/\n' >> "$VAULT/.gitignore"
  echo "added /services/ to .gitignore"
fi

if [ -e "$VAULT/services/$SVC/.git" ]; then
  echo "services/$SVC is already checked out"
elif git -C "$VAULT" show-ref --verify -q "refs/heads/$SVC"; then
  git -C "$VAULT" worktree add -q "services/$SVC" "$SVC"
  echo "checked out branch $SVC at services/$SVC"
elif git -C "$VAULT" show-ref --verify -q "refs/remotes/origin/$SVC"; then
  git -C "$VAULT" worktree add -q --track -b "$SVC" "services/$SVC" "origin/$SVC"
  echo "checked out origin/$SVC at services/$SVC"
else
  git -C "$VAULT" worktree add -q --orphan -b "$SVC" "services/$SVC"
  echo "created orphan branch $SVC at services/$SVC"
fi

echo "next:"
echo "  1. commit .gitignore on the main branch"
echo "  2. tell the profile where the service is: adlc profile set services.$SVC.path services/$SVC"
echo "  3. set its layers and gate commands (the init skill does this), then adlc profile verify-gates --service $SVC"
