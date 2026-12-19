#!/usr/bin/env bash
# Build a case workspace from fixture layers, in order, into the current directory.
# Called from a case's scaffold.sh (claude plugin eval --scaffold runs it in the
# case workspace). Arguments are layer names under evals/_fixtures/, plus:
#   @services  git init in each service folder, so the footprint snapshot works
#   @verified  run every gate command of the profile once, so the readiness verdict is yes
#   @commit    git init + commit everything so far (later layers become uncommitted changes)
set -euo pipefail
FIX="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN="$(cd "$FIX/../.." && pwd)"
for layer in "$@"; do
  case "$layer" in
    @services)
      for s in services/*/; do [ -d "$s" ] && git init -q "$s"; done ;;
    @verified)
      python3 "$PLUGIN/bin/adlc" profile verify-gates >/dev/null ;;
    @commit)
      git init -q && git add -A \
        && git -c user.name=eval -c user.email=eval@example.invalid commit -qm "fixture baseline" ;;
    *)
      [ -d "$FIX/$layer" ] || { echo "unknown fixture layer: $layer" >&2; exit 2; }
      cp -R "$FIX/$layer/." . ;;
  esac
done
