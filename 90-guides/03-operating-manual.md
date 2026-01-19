# Guide: SDLC + Project Management Operating Manual (Phase A)

**Purpose:** A practical, repeatable operating model for running projects with space_framework  
**Audience:** Project Managers, Tech Leads, CODEOWNERS  
**Last Updated:** 2026-01-04  

---

## Scope (Phase A)

This guide defines how to run delivery using:
- GitHub Issues + PRs + Projects
- Canonical labels (`type:*`, `state:*`)
- Lightweight guardrails (no Projects API automation; no auditor-grade controls)

---

## Source of Truth

- **Workflow state:** `state:*` labels (Rule 01)
- **Artifact type:** `type:*` labels (Rule 12)
- **Project board:** operational view only (labels drive board state)

---

## Artifact Flow (Idea -> Release)

1. **Idea** (`type:idea`, `state:idea`)
2. **Epic** (`type:epic`, `state:approved`) links to Idea
3. **Story** (`type:story`, `state:ready`) links to Epic
4. **PR** links to Story (`Closes #<story-id>`)
5. **Release** references merged PRs

See: Rule 01 (State Machine) and Rule 04 (Artifact Linking).

---

## Operating Cadence

### Daily (15 min)

- Review `state:blocked` and `state:on-hold`
- Pull from `state:ready` into `state:in-progress`
- Verify each `state:in-progress` Story has:
  - Epic parent link
  - DoR checklist complete
  - Assignee set

### Weekly Planning (30-60 min)

- Triage `state:approved` -> `state:ready` (DoR check)
- Prioritize Stories (Priority + Points)
- Confirm upcoming releases/targets

### Release Rhythm (per release)

- Confirm Stories in `state:done` have PR evidence
- Apply `state:released` after deployment
- Publish release notes with linked PRs and evidence

---

## Definition of Ready (DoR) in Practice

Before a Story moves to `state:ready`:
- Acceptance criteria are specific and testable
- Non-goals are explicit
- Test approach is documented
- Dependencies are known

See: Rule 02 (Definition of Ready).

---

## Definition of Done (DoD) in Practice

Before a Story moves to `state:done`:
- PR links to the Story
- Evidence mapping is complete
- Tests are passing
- Reviewer approval obtained

See: Rule 03 (Definition of Done).

---

## Evidence and Review Expectations

PRs should include:
- Link to Story (`Closes #<id>`)
- Evidence mapping table
- Test results (if applicable)
- Screenshots for UI changes

See: `50-templates/05-pull-request.md` and Rule 03.

---

## Board Operating Rules

- Keep exactly **one** `state:*` label on each Issue.
- Keep exactly **one** `type:*` label on each Issue.
- Use `state:blocked` and `state:on-hold` to surface impediments.
- Labels are the source of truth; the board should reflect labels, not override them.

See: `90-guides/02-project-boards.md`.

---

## Phase A "Done" Definition

Phase A is considered complete when:
- The board recipe is adopted and used weekly
- Labels are consistent with Rule 12
- DoR/DoD checklists are used in practice
- PRs link to Stories with evidence mapping
- A release uses the standard workflow and evidence

---

## Quick Checklist (Weekly)

- [ ] All `state:ready` Stories have DoR complete
- [ ] All `state:in-progress` Stories have assignees
- [ ] All `state:blocked` have owners and next steps
- [ ] PRs in review include evidence mapping
- [ ] Release notes include linked PRs

---

**Related:** [Rule 01](../20-rules/01-state-machine.md) | [Rule 02](../20-rules/02-definition-of-ready.md) | [Rule 03](../20-rules/03-definition-of-done.md) | [Rule 04](../20-rules/04-artifact-linking.md) | [Rule 12](../20-rules/12-label-taxonomy.md) | [Project Boards](02-project-boards.md)

