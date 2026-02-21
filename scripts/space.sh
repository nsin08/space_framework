#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'TXT'
space.sh (local agent command runner)

Run /commands locally with interactive prompts for missing mandatory fields.

Examples:
  ./scripts/space.sh '/create_issue type:story title:"Add login rate limiting" state:approved assignee:@nsin08'
  ./scripts/space.sh '/create_issue type:story title:"X" assignee:@me description:"..." ac:"AC1" ac:"AC2"'

Supported commands:
  /create_issue

Notes:
  - Uses GitHub CLI (gh). Requires: gh auth login
  - Uses repo templates under .github/ISSUE_TEMPLATE/
TXT
}

require_gh() {
  command -v gh >/dev/null 2>&1 || { echo "gh CLI not found. Install: https://cli.github.com/" >&2; exit 1; }
  if ! gh auth status >/dev/null 2>&1; then
    echo "gh is not authenticated. Run: gh auth login" >&2
    exit 1
  fi
}

tokenize() {
  local s="$1"
  local -a toks=()
  local cur=""
  local inq="0"
  local ch

  while IFS= read -r -n1 ch; do
    if [[ "$ch" == '"' ]]; then
      if [[ "$inq" == "0" ]]; then inq="1"; else inq="0"; fi
      continue
    fi
    if [[ "$inq" == "0" && "$ch" =~ [[:space:]] ]]; then
      if [[ -n "$cur" ]]; then toks+=("$cur"); cur=""; fi
      continue
    fi
    cur+="$ch"
  done <<<"$s"

  if [[ -n "$cur" ]]; then toks+=("$cur"); fi
  printf '%s\n' "${toks[@]}"
}

normalize_login() {
  local v="$1"
  v="${v#@}"
  echo "$v"
}

get_labels() {
  gh label list --limit 1000 --json name -q '.[].name' 2>/dev/null | sed 's/\r$//'
}

ensure_label() {
  local name="$1"
  local description="$2"
  local color="$3"
  local existing="$4"

  if echo "$existing" | grep -Fxq "$name"; then return 0; fi

  read -r -p "Missing label '$name'. Create it now? (y/N) " ans
  case "${ans:-}" in
    y|Y|yes|YES) ;;
    *) echo "Missing required label '$name'." >&2; return 1 ;;
  esac

  gh label create "$name" --description "$description" --color "$color" >/dev/null
}

type_meta() {
  case "$1" in
    idea|feature-request) echo "type:idea|fbca04|Idea work item" ;;
    epic) echo "type:epic|5319e7|Epic work item" ;;
    story) echo "type:story|1d76db|Story work item" ;;
    task) echo "type:task|bfd4f2|Task work item" ;;
    *) echo "" ;;
  esac
}

state_meta() {
  case "$1" in
    idea) echo "state:idea|c2e0c6|Workflow state: idea" ;;
    approved) echo "state:approved|0e8a16|Workflow state: approved" ;;
    *) echo "" ;;
  esac
}

cmdline="${1:-}"
if [[ -z "$cmdline" || "$cmdline" == "/help" || "$cmdline" == "help" || "$cmdline" == "-h" || "$cmdline" == "--help" ]]; then
  usage
  exit 0
fi

require_gh

mapfile -t toks < <(tokenize "$cmdline")
[[ ${#toks[@]} -gt 0 ]] || { usage; exit 2; }

cmd="${toks[0]}"
cmd="${cmd#/}"
cmd="$(echo "$cmd" | tr '[:upper:]' '[:lower:]')"

if [[ "$cmd" != "create_issue" && "$cmd" != "create-issue" ]]; then
  echo "Unknown /command '$cmd'. Supported: /create_issue" >&2
  exit 2
fi

type=""
title=""
state=""
assignee=""
description=""
epic=""
ac_list=()

for t in "${toks[@]:1}"; do
  [[ "$t" == *:* ]] || continue
  key="${t%%:*}"
  val="${t#*:}"
  key="$(echo "$key" | tr '[:upper:]' '[:lower:]')"
  case "$key" in
    type) type="$val" ;;
    title) title="$val" ;;
    state) state="$val" ;;
    assignee) assignee="$val" ;;
    description) description="$val" ;;
    epic) epic="$val" ;;
    ac|acceptance|acceptancecriteria) ac_list+=("$val") ;;
  esac
done

if [[ -z "$type" ]]; then read -r -p "Missing mandatory field 'type' (idea|feature-request|epic|story|task): " type; fi
if [[ -z "$title" ]]; then read -r -p "Missing mandatory field 'title': " title; fi
if [[ -z "$assignee" ]]; then read -r -p "Missing mandatory field 'assignee' (e.g., @nsin08 or @me): " assignee; fi

type="$(echo "$type" | tr '[:upper:]' '[:lower:]')"
if [[ -z "$state" ]]; then
  default_state="idea"
  case "$type" in epic|story|task) default_state="approved" ;; esac
  read -r -p "Missing mandatory field 'state' (default=$default_state). Enter (idea|approved) or press Enter: " state
  state="${state:-$default_state}"
fi
state="$(echo "$state" | tr '[:upper:]' '[:lower:]')"

assignee="$(normalize_login "$assignee")"
epic="${epic#\#}"

if [[ -z "$description" && ( "$type" == "story" || "$type" == "task" ) ]]; then
  read -r -p "Missing recommended field 'description'. Enter a one-liner (or leave blank): " description
fi

meta="$(type_meta "$type")"
[[ -n "$meta" ]] || { echo "Invalid type '$type'." >&2; exit 2; }
type_label="${meta%%|*}"; rest="${meta#*|}"; type_color="${rest%%|*}"; type_desc="${rest#*|}"

meta="$(state_meta "$state")"
[[ -n "$meta" ]] || { echo "Invalid state '$state' (supported: idea|approved)." >&2; exit 2; }
state_label="${meta%%|*}"; rest="${meta#*|}"; state_color="${rest%%|*}"; state_desc="${rest#*|}"

existing="$(get_labels)"
ensure_label "$type_label" "$type_desc" "$type_color" "$existing"
ensure_label "$state_label" "$state_desc" "$state_color" "$existing"

args=(--type "$type" --title "$title" --state "$state" --assignee "$assignee")
[[ -n "$epic" ]] && args+=(--epic "$epic")
[[ -n "$description" ]] && args+=(--description "$description")
for ac in "${ac_list[@]}"; do
  [[ -n "$ac" ]] && args+=(--ac "$ac")
done

./scripts/create-issue.sh "${args[@]}"

