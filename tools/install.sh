#!/bin/sh
# Installs every skill in skills/ as a real copy (not a link) on this computer,
# so they work in every project even when this folder's drive is not plugged in.
#   ~/.claude/skills/<name>   Claude Code (also read by Cursor and GitHub Copilot)
#   ~/.agents/skills/<name>   Codex, Cursor, GitHub Copilot, Gemini CLI
# Run it again after changing a skill: it replaces the old copies.
#   --no-claude   leaves ~/.claude/skills alone, for when Claude has the astrolay plugin
# A skill of your own with the same name is never replaced: it stops before changing anything.
set -eu
case "${1-}" in
  "") claude="$HOME/.claude/skills" ;;
  --no-claude) claude= ;;
  *) echo "Usage: install.sh [--no-claude]" >&2; exit 2 ;;
esac
REPO=$(cd "$(dirname "$0")/.." && pwd)
MARK=.astrolay # in every folder this script makes

# Ours: it has the mark, or (made before there was a mark) the same SKILL.md.
ours() {
  [ -f "$1/$MARK" ] || cmp -s "$1/SKILL.md" "$2/SKILL.md"
}

taken=
for dest in ${claude:+"$claude"} "$HOME/.agents/skills"; do
  for src in "$REPO"/skills/*/; do
    to="$dest/$(basename "$src")"
    if [ -e "$to" ] || [ -L "$to" ]; then
      ours "$to" "$src" || taken="$taken  $to
"
    fi
  done
done
if [ -n "$taken" ]; then
  {
    echo "Stopped. Nothing was changed. These skills have the same name but didn't come from this installer:"
    printf '%s' "$taken"
    echo "Rename or move them, then run this again. If one is an old copy of ours, delete it."
  } >&2
  exit 1
fi

for dest in ${claude:+"$claude"} "$HOME/.agents/skills"; do
  mkdir -p "$dest"
  for src in "$REPO"/skills/*/; do
    name=$(basename "$src")
    rm -rf "${dest:?}/$name"
    rsync -r --exclude '._*' --exclude '.DS_Store' "$src" "$dest/$name/"
    echo "Installed by $REPO/tools/install.sh, which replaces this folder." > "$dest/$name/$MARK"
  done
  echo "Installed $(ls -d "$REPO"/skills/*/ | wc -l | tr -d ' ') skills in $dest"
done
