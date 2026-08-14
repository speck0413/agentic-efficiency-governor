#!/usr/bin/env bash
set -euo pipefail

apply=false
if [[ "${1:-}" == "--apply" ]]; then
  apply=true
elif [[ $# -gt 0 ]]; then
  echo "Usage: $0 [--apply]" >&2
  exit 2
fi

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
stamp="$(date -u +%Y%m%dT%H%M%SZ)"

install_link() {
  local source_path="$1"
  local target_path="$2"
  echo "$target_path -> $source_path"
  if [[ "$apply" != true ]]; then
    return
  fi
  mkdir -p "$(dirname "$target_path")"
  if [[ -L "$target_path" ]] && [[ "$(readlink "$target_path")" == "$source_path" ]]; then
    return
  fi
  if [[ -e "$target_path" || -L "$target_path" ]]; then
    mv "$target_path" "${target_path}.backup-${stamp}"
  fi
  ln -s "$source_path" "$target_path"
}

echo "Planned public skill installation:"
for skill_path in "$repo_root"/skills/*; do
  [[ -d "$skill_path" ]] || continue
  skill_name="$(basename "$skill_path")"
  install_link "$skill_path" "$HOME/.agents/skills/$skill_name"
  install_link "$skill_path" "$HOME/.claude/skills/$skill_name"
done

if [[ "$apply" == true ]]; then
  echo "Public skills installed."
else
  echo "Preview only. Re-run with --apply to make these changes."
fi

