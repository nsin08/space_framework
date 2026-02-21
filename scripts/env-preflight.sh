#!/usr/bin/env bash
set -euo pipefail

os="$(uname -s 2>/dev/null || echo unknown)"
case "$os" in
  Linux) os_name="linux" ;;
  Darwin) os_name="macos" ;;
  *) os_name="unknown" ;;
esac

is_wsl="false"
if [[ -n "${WSL_DISTRO_NAME:-}" ]]; then
  is_wsl="true"
elif [[ -r /proc/version ]] && grep -qi microsoft /proc/version; then
  is_wsl="true"
fi

has_git="false"
command -v git >/dev/null 2>&1 && has_git="true"

git_root="null"
if [[ "$has_git" == "true" ]]; then
  if git_root_raw="$(git rev-parse --show-toplevel 2>/dev/null)"; then
    git_root="\"${git_root_raw}\""
  fi
fi

has_gh="false"
command -v gh >/dev/null 2>&1 && has_gh="true"

gh_authed="null"
if [[ "$has_gh" == "true" ]]; then
  if gh auth status >/dev/null 2>&1; then
    gh_authed="true"
  else
    gh_authed="false"
  fi
fi

cwd="$(pwd)"

cat <<JSON
{
  "shell": "bash",
  "os": "${os_name}",
  "is_wsl": ${is_wsl},
  "cwd": "${cwd}",
  "git": { "present": ${has_git}, "root": ${git_root} },
  "gh": { "present": ${has_gh}, "authed": ${gh_authed} }
}
JSON

