#!/bin/sh
# Gets the newest skills from GitHub and installs them for every AI tool on this computer.
# For Codex, Cursor, Copilot and Gemini CLI. Claude updates by itself: see README.md.
#   --no-claude   leaves ~/.claude/skills alone, for when Claude has the astrolay plugin
set -eu
case "${1-}" in
  "" | --no-claude) ;;
  *) echo "Usage: update.sh [--no-claude]" >&2; exit 2 ;;
esac
REPO=$(cd "$(dirname "$0")/.." && pwd)
before=$(git -C "$REPO" rev-parse HEAD)
git -C "$REPO" pull --ff-only --quiet
after=$(git -C "$REPO" rev-parse HEAD)
if [ "$before" = "$after" ]; then
  echo "Already the newest version."
else
  echo "What changed:"
  git -C "$REPO" log --format='  %cs  %s' "$before..$after"
fi
sh "$REPO/tools/install.sh" "$@"
