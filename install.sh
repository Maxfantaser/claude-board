#!/usr/bin/env bash
# claude-board installer.
#   ./install.sh                 install all agents for the current user (~/.claude/agents)
#   ./install.sh --project       install into the current project (./.claude/agents)
#   ./install.sh --only board,legal   install only some departments (board, legal, language, video, sales)
#   ./install.sh --scaffold      also create ./board/ (brand.md, checklists, legal & language knowledge bases) — never overwrites
#   ./install.sh --hooks         also copy the guard hooks into ./.claude/hooks (see hooks/README.md)
#   ./install.sh --force         overwrite agent files that already exist
#   ./install.sh --dry-run       show what would happen
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET="$HOME/.claude/agents"
ONLY="board,legal,language,video,sales"
SCAFFOLD=0; HOOKS=0; FORCE=0; DRY=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --project) TARGET="$PWD/.claude/agents" ;;
    --user) TARGET="$HOME/.claude/agents" ;;
    --only) ONLY="$2"; shift ;;
    --scaffold) SCAFFOLD=1 ;;
    --hooks) HOOKS=1 ;;
    --force) FORCE=1 ;;
    --dry-run) DRY=1 ;;
    -h|--help) sed -n '2,9p' "$0"; exit 0 ;;
    *) echo "Unknown option: $1" >&2; exit 1 ;;
  esac
  shift
done

run() { if [[ $DRY -eq 1 ]]; then echo "[dry-run] $*"; else "$@"; fi; }

run mkdir -p "$TARGET"
installed=0; skipped=0
IFS=',' read -ra DEPTS <<< "$ONLY"
for dept in "${DEPTS[@]}"; do
  src="$HERE/agents/$dept"
  [[ -d "$src" ]] || { echo "No such department: $dept" >&2; exit 1; }
  for f in "$src"/*.md; do
    dest="$TARGET/$(basename "$f")"
    if [[ -e "$dest" && $FORCE -eq 0 ]]; then
      skipped=$((skipped+1)); continue
    fi
    run cp "$f" "$dest"; installed=$((installed+1))
  done
done
echo "Agents: $installed installed, $skipped skipped (already present; use --force to overwrite) -> $TARGET"

if [[ $SCAFFOLD -eq 1 ]]; then
  # copy templates without overwriting anything the user already has
  while IFS= read -r -d '' f; do
    rel="${f#$HERE/templates/}"
    dest="$PWD/$rel"
    if [[ ! -e "$dest" ]]; then
      run mkdir -p "$(dirname "$dest")"
      run cp "$f" "$dest"
    fi
  done < <(find "$HERE/templates" -type f -print0)
  echo "Scaffold: ./board/ ready (existing files kept). Fill in board/brand.md first."
fi

if [[ $HOOKS -eq 1 ]]; then
  run mkdir -p "$PWD/.claude/hooks"
  run cp "$HERE/hooks/secret_guard.py" "$HERE/hooks/language_guard.py" "$PWD/.claude/hooks/"
  echo "Hooks copied to ./.claude/hooks. Merge hooks/settings.example.json into ./.claude/settings.json to enable them."
fi

echo "Done. Restart Claude Code (or run /agents) to see the new agents."
