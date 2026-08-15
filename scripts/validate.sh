#!/usr/bin/env bash
set -euo pipefail

repository="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

if ! command -v uvx >/dev/null 2>&1; then
  echo "error: uvx is required; install uv from https://docs.astral.sh/uv/" >&2
  exit 1
fi

found=0
for skill_file in "$repository"/skills/*/SKILL.md; do
  if [[ ! -f "$skill_file" ]]; then
    continue
  fi

  found=1
  skill_directory="$(dirname "$skill_file")"
  uvx --from 'skills-ref==0.1.1' agentskills validate "$skill_directory"
done

if [[ "$found" -eq 0 ]]; then
  echo "error: no skills/*/SKILL.md files found" >&2
  exit 1
fi
