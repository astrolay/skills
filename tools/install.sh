#!/bin/sh
# Installs every skill in skills/ as a real copy (not a link) on this computer,
# so they work in every project even when this folder's drive is not plugged in.
#   ~/.claude/skills/<name>   Claude Code (also read by Cursor and GitHub Copilot)
#   ~/.agents/skills/<name>   Codex, Cursor, GitHub Copilot, Gemini CLI
# Run it again after changing a skill: it replaces the old copies.
set -eu
REPO=$(cd "$(dirname "$0")/.." && pwd)
for dest in "$HOME/.claude/skills" "$HOME/.agents/skills"; do
  mkdir -p "$dest"
  for src in "$REPO"/skills/*/; do
    name=$(basename "$src")
    rm -rf "${dest:?}/$name"
    rsync -r --exclude '._*' --exclude '.DS_Store' "$src" "$dest/$name/"
  done
  echo "Installed $(ls -d "$REPO"/skills/*/ | wc -l | tr -d ' ') skills in $dest"
done
