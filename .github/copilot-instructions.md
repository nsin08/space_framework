# Copilot Instructions: space_framework

**Repository:** https://github.com/nsin08/space_framework  
**Purpose:** Governance framework (rules, roles, templates, enforcement)  
**Scope:** These instructions apply to changes in this repo too (self-enforced)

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
