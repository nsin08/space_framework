# Local Agent `/commands` Runner

This repo supports a **local** `/command` runner intended for agents (Codex/Cline) and humans to execute governance actions deterministically via `gh`, with **interactive prompting** when mandatory fields are missing.

## Why local?

GitHub Actions cannot prompt a user interactively. Local runners can.

## Preflight

- Ensure GitHub CLI is installed and authenticated: `gh auth status`
- (Optional) Detect environment: `scripts/env-preflight.ps1` or `scripts/env-preflight.sh`

## Run `/commands`

### PowerShell (Windows)

- `scripts/space.ps1`

Example:
- `.\scripts\space.ps1 '/create_issue type:story title:"Add rate limiting" state:approved assignee:@nsin08 description:"Implement token bucket" ac:"429 on burst"'`

### bash/zsh (macOS / Linux / WSL)

- `scripts/space.sh`

Example:
- `./scripts/space.sh '/create_issue type:story title:"Add rate limiting" state:approved assignee:@nsin08 description:"Implement token bucket" ac:"429 on burst"'`

## Mandatory field behavior

For `/create_issue`, the runner will prompt for missing mandatory fields:
- `type`, `title`, `state`, `assignee`

It also enforces prerequisites:
- required `type:*` and `state:*` labels exist (offers to create them)
- templated body is always used (from `.github/ISSUE_TEMPLATE/`)

