# Changelog

All notable changes to the space_framework are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added

#### Rule 13: GitHub Workflow Integration (Issue #29)

- Comprehensive GitHub Issues, PRs, and Projects workflow documentation
- **PR review routing:** Role-based automatic reviewer assignment (Architect/Reviewer/PenTester/CODEOWNER)
- **Auto-state transitions:** PR events trigger Issue state changes (open → in-review, merge → done)
- **1:1 PR-Issue linking:** Enforcement of exactly one `Closes #<id>` per PR
- **Multi-role idea initiation:** Client, PO, EM, or Architect can create ideas
- **Multi-role approval:** Client, PO, EM, or Architect can approve ideas (add `state:approved`)
- **Collaborative grooming:** PO or Architect can transition `approved → ready` (business + technical validation)
- **Engineering Manager (EM) role:** Added to workflow for technical debt/refactoring initiatives
- **Enforcement Workflow 18:** `70-enforcement/18-github-workflow.yml` implements all automation
- **Migration Guide:** `90-guides/04-github-workflow-migration.md` for existing projects
- **Updated templates:** Issue templates and PR template now reference Rule 13 workflow

### Changed

#### BREAKING CHANGE: Collaborative Model (Issue #29 Refinement)

- **Rule 01: State Machine**
  - `Approved → Ready` transition now authorized by **PO or Architect** (previously Architect only)
  - `In Review → Done` transition now authorized by **Reviewer or CODEOWNER** (previously CODEOWNER only)
  - **Rationale:** Aligns with industry practice (Jira, GitHub, Azure DevOps) where grooming is collaborative and QA/Reviewer can merge
- **Rule 06: Merge Authority**
  - **Title changed:** "CODEOWNER Merge Only" → "Reviewer & CODEOWNER Merge Authority"
  - **Previous:** Only CODEOWNER could merge PRs
  - **Now:** Reviewer OR CODEOWNER can merge after required approvals
  - **CODEOWNER approval still required** (enforced by branch protection), but merge action can be performed by either role
  - **Benefit:** Balances quality control with team velocity; removes CODEOWNER bottleneck
- **Rule 13: GitHub Workflow Integration**
  - Transition table updated to reflect PO/Architect grooming collaboration
  - PR lifecycle updated: "Reviewer or CODEOWNER eligible to merge"
  - Assignment rules: `state:approved` assignee can be "PO or Architect"
- **90-guides/01-framework-adoption.md** — Added Rule 13 setup instructions (CODEOWNERS, branch protection, GitHub Project configuration)
- **90-guides/03-operating-manual.md** — Added role-specific daily workflows implementing Rule 13

### Technical Details

- **Deliverables:** Rule 13 (445 lines), Enforcement 18 (410 lines), Migration Guide (560 lines)
- **Automation:** 6 workflow jobs (label enforcement, state transitions, PR validation, auto-routing, notifications)
- **Integration:** Seamless integration with existing Rules 01, 04, 06, 07, 12
- **Migration Impact:** Repos using strict CODEOWNER-only merge must update branch protection settings

---

## [1.0.0-alpha] — Phase A: Adoption + Consistency — 2026-01-06

### Phase A Overview

Phase A establishes a lightweight, turnkey governance framework focused on **ease of adoption** and **consistency enforcement**. Teams can adopt space_framework in < 10 minutes with clear, repeatable steps. GitHub Projects provides operational visibility. CI quality gates prevent documentation drift.

**Status:** Ready for downstream adoption.

### Added

#### 1. GitHub Projects Board Recipe (#3)

- Minimal, tokenless board setup (< 15 min)
- Canonical `type:*` and `state:*` label-driven views
- Recommended fields and operating cadence (daily/weekly)
- Failure modes documentation (multiple state labels, missing types, etc.)
- **Deliverable:** [90-guides/02-project-boards.md](90-guides/02-project-boards.md)

#### 2. Installation UX + Scripts (#4)

- Downstream repo installation guide (< 10 min)
- PowerShell installer script (idempotent, reusable)
- Verification checklist (repo settings + workflow validation)
- Target layout: `.github/ISSUE_TEMPLATE/`, `.github/workflows/`, `.github/pull_request_template.md`
- **Deliverable:** [90-guides/01-framework-adoption.md](90-guides/01-framework-adoption.md)

#### 3. Framework Quality Gates (#5)

- Markdown lint workflow (enforces style consistency)
- Internal link checker (detects broken references)
- External link handling (pragmatic, best-effort)
- Ignore rules for flaky URLs
- **Deliverable:** [70-enforcement/](70-enforcement/) workflows (markdown-lint, link-check)

#### 4. Canonical Label Taxonomy (#6)

- Documented `type:*` labels: `idea`, `epic`, `story`, `task`, `bug`, `question`
- Documented `state:*` labels: `approved`, `ready`, `in-progress`, `in-review`, `done`, `released`
- Alignment across templates, docs, and enforcement workflows
- Label setup checklist for new repos
- **Deliverable:** [20-rules/12-label-taxonomy.md](20-rules/12-label-taxonomy.md)

#### 5. SDLC + PM Operating Manual (#10)

- Day-to-day operational cadence (daily triage, weekly planning, release rhythm)
- Label/state → Project board mapping
- Work decomposition: Idea → Epic → Story flow
- PR template usage and evidence expectations
- Phase A "done" definition aligned to framework rules
- **Deliverable:** [90-guides/03-operating-manual.md](90-guides/03-operating-manual.md)

#### 6. End-to-End Demo Reference (#8)

- Complete walkthrough scenario (small feature)
- Step-by-step workflow execution
- Evidence screenshots/logs (labels, artifacts, PR checks, board state)
- Repeatable by second user following instructions only
- **Deliverable:** [60-examples/08-end-to-end-demo.md](60-examples/08-end-to-end-demo.md)

#### 7. Framework Release + Versioning (#9)

- SemVer guidance for framework (major/minor/patch definitions)
- Changelog format and upgrade notes expectations
- Downstream pin/upgrade strategy (copy vs. submodule vs. subtree with tradeoffs)
- Release checklist for maintainers
- **Deliverable:** [90-guides/09-framework-release.md](90-guides/09-framework-release.md)

### Phase A Success Criteria — All Met ✓

| Criterion                    | Evidence                             | Status |
| ---------------------------- | ------------------------------------ | ------ |
| Downstream adoption < 10 min | Installation UX guide + scripts      | ✅     |
| Board setup < 15 min         | Projects recipe with checklist       | ✅     |
| Broken links fail CI         | Markdown lint + link check workflows | ✅     |
| Canonical labels             | Label taxonomy doc + alignment       | ✅     |
| PM operating manual          | Day-to-day cadence + board mapping   | ✅     |
| End-to-end demo              | Complete walkthrough with evidence   | ✅     |
| Versioning strategy          | SemVer + upgrade path                | ✅     |

### Non-Goals (Explicitly Out of Scope)

- Auditor-grade control plane (Phase B)
- Hard enforcement via GitHub App/webhooks (Phase B)
- Immutable external audit store (Phase B)
- Cryptographic verification tooling (Phase B)
- Full compliance evidence generation/export pack automation (Phase B)
- Projects API token-based automation (Phase A keeps board setup tokenless)

### Dependencies & Notes

- All Phase A stories completed and in `state:done`
- Framework ready for downstream adoption
- Phase B planning: Control plane + enforcement automation

### Upgrade & Adoption Guide

#### For Downstream Projects

1. **Pin this version:** Reference `space_framework@1.0.0-alpha` in your `.github/` or submodule
2. **Run installer:** Use [90-guides/01-framework-adoption.md](90-guides/01-framework-adoption.md) setup instructions
3. **Verify:** Run checklist to confirm templates/workflows active
4. **Configure board:** Follow [90-guides/02-project-boards.md](90-guides/02-project-boards.md)
5. **Onboard team:** Reference [90-guides/03-operating-manual.md](90-guides/03-operating-manual.md)

#### For Framework Upgrades

- Phase A → Phase B: Breaking changes expected. Upgrade notes will be explicit.
- Submodule users: `git submodule update --remote` to fetch latest
- Subtree users: Manual refresh required; see [90-guides/09-framework-release.md](90-guides/09-framework-release.md)
- Copy users: Re-run installer script with `--force` flag for idempotent updates

---

## Roadmap

### Phase B (Planning) — Auditor-Grade Control Plane

Hard enforcement via GitHub App webhooks, immutable audit logging, and cryptographic verification.

**Target:** TBD

---

**Framework:** space_framework  
**Repository:** https://github.com/nsin08/space_framework  
**License:** Proprietary — All rights reserved.
