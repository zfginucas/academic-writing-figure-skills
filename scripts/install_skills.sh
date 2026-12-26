#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILLS_SRC="${REPO_ROOT}/skills"

TARGETS=("${HOME}/.agents/skills")
if [[ "${1:-}" == "--all" ]]; then
  TARGETS+=("${HOME}/.claude/skills" "${HOME}/.codex/skills")
fi

count=0
for dest_root in "${TARGETS[@]}"; do
  mkdir -p "${dest_root}"
  for sd in "${SKILLS_SRC}"/*/; do
    skill_name="$(basename "${sd}")"
    dst="${dest_root}/${skill_name}"
    rm -rf "${dst}"
    cp -R "${sd%/}" "${dst}"
    echo "[INSTALLED] ${skill_name} -> ${dst}"
    count=$((count + 1))
  done
done

echo "Done! Completed ${count} skill installation(s)."
