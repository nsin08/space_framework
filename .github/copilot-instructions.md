# Copilot Instructions: space_framework

**Repository:** https://github.com/nsin08/space_framework  
**Purpose:** Governance framework (rules, roles, templates, enforcement)  
**Scope:** These instructions apply to changes in this repo too (self-enforced)

---

## Environment Awareness (Reduce Retries)

You MUST adapt commands to the user's actual environment instead of guessing.

### 1) Preflight (run once per session before GitHub/Git)

- Detect shell + OS and stick to that syntax for the rest of the session.
  - If the environment is unknown, ask the user: **OS + shell + terminal** (Windows PowerShell vs WSL bash vs macOS zsh).
  - If this repo's helper scripts are available, prefer:
    - PowerShell: `scripts/env-preflight.ps1`
    - bash/zsh (Linux/macOS/WSL): `scripts/env-preflight.sh`
  - If PowerShell: do NOT output bash syntax (`||`, `export`, `grep`, `$VAR`).
  - If bash/zsh: do NOT output PowerShell syntax (`Get-ChildItem`, `$env:VAR`, `;` chains with PowerShell cmdlets).
- Detect tool availability and auth before attempting actions:
  - `git` present? (`git --version`)
  - `gh` present? (`gh --version`)
  - If you are about to create Issues/PRs/labels: `gh auth status` (if not authenticated, STOP and ask the user to authenticate; do not try alternate approaches).

### 1a) Command Emission Rule (must-follow)

- Emit **one** command variant matching the detected shell (PowerShell **or** bash). Do not mix syntaxes.
- If the user explicitly asks for both, provide both variants labeled clearly.

### 2) GitHub Tooling Policy

- Prefer `gh` for all GitHub operations (issues/PRs/labels).
- Use GitHub MCP only if the user explicitly asks to use it (and only after a capability check confirms it is available).
- Do not “try multiple approaches” for the same action. If `gh` fails, surface the error and ask for the missing permission/auth/inputs.

### 3) Branch Safety

- Do not push directly to protected branches (e.g., `main`, `develop`, `release/*`) unless the user explicitly requests it.
- Prefer feature branches and PR-based changes; branch protection should enforce the policy server-side, but you should still avoid generating commands that will predictably fail.

---

## Load Order (Required)

1. `10-roles/00-shared-context.md` (response format + hard constraints)
2. Your role file in `10-roles/` (as applicable)
3. The specific rules you touch in `20-rules/`

---

## What This Repo Is

This repository is the **space_framework** governance control plane:
- **Roles:** `10-roles/`
- **Rules:** `20-rules/`
- **Templates:** `50-templates/`
- **Enforcement (source of truth):** `70-enforcement/`
- **Guides:** `90-guides/`

Downstream repos adopt this framework using `90-guides/01-framework-adoption.md`.

---

## Self-Enforcement (This Repo)

This repo contains **active enforcement** under:
- `.github/workflows/` (workflows that run in this repo)
- `.github/ISSUE_TEMPLATE/` and `.github/pull_request_template.md`
- `.github/CODEOWNERS`

**Source of truth for enforcement workflows remains:** `70-enforcement/`.  
When modifying enforcement, keep `.github/workflows/*.yml` in sync with `70-enforcement/*.yml`.

---

## Branch Protection Policy

Follow `20-rules/06-codeowner-merge-only.md` and `90-guides/01-framework-adoption.md`.

- **Override/bypass actor:** `@nsin08` only
- **No self-approval**
- **Approvals by target branch:** `main=2`, `develop=1`, `release/*=2`, `hotfix/*=1`

---

## Rule 11: Context Hygiene (This Repo)

Committed (durable):
- `.context/project/` (architecture, governance notes, archives)
- `.context/sprint/` (sprint artifacts)

Git-ignored (local-only):
- `.context/temp/` (scratch/drafts)
- `.context/issues/` (issue workspaces)
- `.context/reports/` (generated reports)

Do not add unclassified files directly under `.context/`.

---

## Hard Boundaries

Per `20-rules/10-ai-agent-boundaries.md`:
- Do not merge PRs
- Do not approve PRs
- Do not bypass required process checks

---

## Key References

- Adoption guide (incl. one-shot setup prompt): `90-guides/01-framework-adoption.md`
- Branch protection rule: `20-rules/06-codeowner-merge-only.md`
- Approval gates: `20-rules/05-approval-gates.md`
- File organization: `20-rules/11-file-organization.md`
