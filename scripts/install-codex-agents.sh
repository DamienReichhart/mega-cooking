#!/usr/bin/env bash
# Install the mega-cooking role agents for Codex.
#
# Codex plugins cannot ship custom agents, so this copies them into an agents
# directory Codex reads. Without them the skill still works: it falls back to
# default agents with the role text pasted into each brief.
#
#   scripts/install-codex-agents.sh            install for your user (~/.codex/agents)
#   scripts/install-codex-agents.sh --project  install for the current project (.codex/agents)
set -euo pipefail

src="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)/plugins/mega-cooking/codex-agents"
if [ "${1:-}" = "--project" ]; then
  dest="$PWD/.codex/agents"
else
  dest="${CODEX_HOME:-$HOME/.codex}/agents"
fi

mkdir -p "$dest"
count=0
for file in "$src"/mc_*.toml; do
  cp "$file" "$dest/"
  count=$((count + 1))
done
echo "Installed $count mega-cooking agents into $dest"
