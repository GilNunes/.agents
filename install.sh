#!/usr/bin/env bash
# Links the agents into OpenCode and VS Code. Running it again is safe.
set -euo pipefail

src=~/.agents
oc=~/.config/opencode
vs=~/.copilot

if [ ! "$(dirname "${BASH_SOURCE[0]}")" -ef "$src" ]; then
  echo "Clone or link this repository to ~/.agents first, because the agents read their files there." >&2
  exit 1
fi

# Removes the broken links that another branch left behind.
clean() { find "$1" -maxdepth 2 -xtype l -lname '*/.agents/*' -delete; }

# Links the principles, and keeps a file of your own.
principles() {
  if [ -e "$1" ] && [ ! "$1" -ef "$src/instructions.md" ]; then
    echo "  kept your own $1, so the principles aren't linked"
  else
    ln -sf "$src/instructions.md" "$1"
  fi
}

echo "VS Code"
mkdir -p "$vs/agents"
clean "$vs"
ln -sf "$src"/vscode/*.agent.md "$vs/agents/"
principles "$vs/copilot-instructions.md"
echo "  linked"

echo "OpenCode"
if ! command -v opencode >/dev/null; then
  echo "  not installed, skipped"
  exit 0
fi
mkdir -p "$oc/agents" "$oc/commands"
clean "$oc"
ln -sf "$src"/agents/*.md "$oc/agents/"
# The same coder on a stronger model. Its name is the name of the link.
ln -sf "$src/agents/coder.md" "$oc/agents/coder-hard.md"
ln -sf "$src"/commands/*.md "$oc/commands/"
principles "$oc/AGENTS.md"
echo "  linked"

# The models belong to you after the first run: Settings, Roles.
if cat "$oc"/opencode.json* 2>/dev/null | grep -q '"coder-hard"'; then
  echo "  kept your models"
else
  opencode api PATCH /api/experimental/config --data '{"agents": {
    "coder":      {"model": "github-copilot/claude-sonnet-5.5#high"},
    "coder-hard": {"model": "github-copilot/claude-opus-5.5#medium"},
    "reviewer":   {"model": "github-copilot/gpt-6.2-sol#high"},
    "researcher": {"model": "github-copilot/gpt-6.2-sol#medium"},
    "explore":    {"model": "github-copilot/claude-sonnet-5.5#medium"}
  }}'
  echo "  models set"
fi
