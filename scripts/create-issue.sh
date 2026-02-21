#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'TXT'
create-issue.sh

Creates a GitHub issue using gh + an issue template, then applies governance labels.

Usage (bash/zsh):
  ./scripts/create-issue.sh --type story --title "Add auth"
  ./scripts/create-issue.sh --type epic --title "Auth epic" --repo owner/repo
  ./scripts/create-issue.sh --type feature-request --title "New feature"

Options:
  --type   idea|feature-request|epic|story|task
  --title  Issue title
  --assignee GitHub login (e.g., nsin08 or @nsin08)
  --epic   Parent epic issue number (e.g., 12)
  --description Short description to inject into template placeholders
  --ac     Acceptance criteria (repeatable; up to first 3 used)
  --repo   Optional (e.g., owner/repo). Defaults to current repo context.
  --state  Optional override: idea|approved. If omitted, defaults by type.
  -h|--help Show help
TXT
}

require_gh() {
  command -v gh >/dev/null 2>&1 || { echo "gh CLI not found. Install: https://cli.github.com/" >&2; exit 1; }
  gh --version >/dev/null 2>&1 || true
  if ! gh auth status >/dev/null 2>&1; then
    echo "gh is not authenticated. Run: gh auth login" >&2
    exit 1
  fi
}

template_for_type() {
  case "$1" in
    idea) echo "01-idea.md" ;;
    feature-request) echo "07-feature-request.md" ;;
    epic) echo "02-epic.md" ;;
    story) echo "03-story.md" ;;
    task) echo "04-task.md" ;;
    *) echo "" ;;
  esac
}

template_body_to_file() {
  local template_file="$1"
  local out_file="$2"
  local type="$3"
  local state_label="$4"
  local assignee_login="$5"
  local epic="$6"
  local description="$7"

  local template_path=".github/ISSUE_TEMPLATE/${template_file}"
  if [[ ! -f "$template_path" ]]; then
    echo "Template not found: $template_path" >&2
    return 1
  fi

  # Strip optional YAML frontmatter (--- ... ---) used by GitHub issue templates.
  awk -v type="$type" \
      -v state_label="$state_label" \
      -v assignee_login="$assignee_login" \
      -v epic="$epic" \
      -v description="$description" \
      -v ac1="${ac_list[0]:-}" \
      -v ac2="${ac_list[1]:-}" \
      -v ac3="${ac_list[2]:-}" '
    BEGIN { in_yaml=0; yaml_done=0; line=0 }
    NR==1 && $0 ~ /^---[[:space:]]*$/ { in_yaml=1; next }
    in_yaml==1 && $0 ~ /^---[[:space:]]*$/ { in_yaml=0; yaml_done=1; next }
    in_yaml==1 { next }
    FNR==1 {
      ts=strftime("%Y-%m-%dT%H:%M:%SZ", systime())
      meta="<!-- space_framework:create_issue type=" type " state_label=" state_label
      if (assignee_login != "") meta=meta " assignee=" assignee_login
      if (epic != "") meta=meta " epic=" epic
      meta=meta " created_at=" ts " -->"
      print meta "\n"
    }
    {
      line=$0
      if (epic != "" && line ~ /^Parent:[[:space:]]*#<!--[[:space:]]*epic-id[[:space:]]*-->/) {
        line="Parent: #" epic
      }
      if (description != "" && line ~ /<!--[[:space:]]*What needs to be done\?[[:space:]]*-->/) {
        line=description
      }
      if (ac1 != "" && line ~ /^1\.[[:space:]]*\[[[:space:]]\][[:space:]]*$/) line="1. [ ] " ac1
      if (ac2 != "" && line ~ /^2\.[[:space:]]*\[[[:space:]]\][[:space:]]*$/) line="2. [ ] " ac2
      if (ac3 != "" && line ~ /^3\.[[:space:]]*\[[[:space:]]\][[:space:]]*$/) line="3. [ ] " ac3
      print line
    }
  ' "$template_path" > "$out_file"
}

labels_for_type_and_state() {
  local type="$1"
  local state="${2:-}"

  local type_label=""
  case "$type" in
    idea|feature-request) type_label="type:idea" ;;
    epic) type_label="type:epic" ;;
    story) type_label="type:story" ;;
    task) type_label="type:task" ;;
    *) echo "" ; return 0 ;;
  esac

  local default_state="idea"
  case "$type" in
    epic|story|task) default_state="approved" ;;
  esac

  local state_value="${state:-$default_state}"
  if [[ "$state_value" != "idea" && "$state_value" != "approved" ]]; then
    echo "INVALID_STATE:${state_value}"
    return 0
  fi

  echo "${type_label},state:${state_value}"
}

type=""
title=""
assignee=""
epic=""
description=""
ac_list=()
repo=""
state=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --type) type="${2:-}"; shift 2 ;;
    --title) title="${2:-}"; shift 2 ;;
    --assignee) assignee="${2:-}"; shift 2 ;;
    --epic) epic="${2:-}"; shift 2 ;;
    --description) description="${2:-}"; shift 2 ;;
    --ac) ac_list+=("${2:-}"); shift 2 ;;
    --repo) repo="${2:-}"; shift 2 ;;
    --state) state="${2:-}"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown argument: $1" >&2; usage; exit 2 ;;
  esac
done

if [[ -z "$type" || -z "$title" ]]; then
  usage
  exit 2
fi

require_gh

template="$(template_for_type "$type")"
if [[ -z "$template" ]]; then
  echo "Unknown --type '$type'. Allowed: idea, feature-request, epic, story, task" >&2
  exit 2
fi

labels="$(labels_for_type_and_state "$type" "$state")"
if [[ "$labels" == INVALID_STATE:* ]]; then
  echo "Invalid --state '${labels#INVALID_STATE:}'. Allowed: idea, approved" >&2
  exit 2
fi

state_label="${labels#*,}"

repo_args=()
if [[ -n "$repo" ]]; then repo_args+=(--repo "$repo"); fi
assignee_args=()
if [[ -n "$assignee" ]]; then
  assignee="${assignee#@}"
  assignee_args+=(--assignee "$assignee")
fi

echo "Creating issue using template '$template'..."
tmp_body="$(mktemp)"
trap 'rm -f "$tmp_body"' EXIT
template_body_to_file "$template" "$tmp_body" "$type" "$state_label" "${assignee#@}" "$epic" "$description"
issue_url="$(gh issue create "${repo_args[@]}" "${assignee_args[@]}" --title "$title" --body-file "$tmp_body" | tr -d '\r')"
if [[ -z "$issue_url" ]]; then
  echo "Failed to create issue (no URL returned by gh)." >&2
  exit 1
fi

issue_number="$(gh issue view "${repo_args[@]}" "$issue_url" --json number -q .number | tr -d '\r')"
echo "Created: $issue_url (#$issue_number)"

echo "Applying labels: $labels"
if gh issue edit "${repo_args[@]}" "$issue_url" --add-label "$labels" >/dev/null 2>&1; then
  echo "Labels applied."
else
  echo "Warning: failed to apply labels automatically. Ensure labels exist: $labels" >&2
fi

echo "Done."
