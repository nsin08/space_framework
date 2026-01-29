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

## Daily Workflow by Role (Rule 13)

### As a Client / Product Owner / Engineering Manager

**Morning (5 min):**

1. Check notifications for Issues awaiting approval
2. Review new `state:idea` items on board

**Creating Ideas:**

- Client → Business features, customer requests
- PO → Product improvements, backlog refinements
- EM → Technical debt, refactoring, infrastructure

**Approving Ideas:**

```bash
# Add state:approved label to greenlight work
gh issue edit <issue-id> --add-label "state:approved"
```

**Daily Check:**

- Review `state:done` items for acceptance testing
- Provide feedback on completed work

---

### As an Architect

**Morning (10 min):**

1. Review `state:approved` items awaiting validation
2. Check assigned PRs for technical review

**Validating Ideas:**

- Assess technical feasibility
- Identify architectural risks
- Estimate complexity

**Approving for Development:**

```bash
# Add state:ready after validation
gh issue edit <issue-id> --add-label "state:ready" --remove-label "state:approved"
```

**PR Review (Advisory):**

- Review all PRs (auto-assigned)
- Focus on architecture, design patterns
- Non-blocking feedback

---

### As a Project Manager

**Morning (15 min):**

1. Check `state:ready` column for assignment
2. Review `state:in-progress` for blockers
3. Check `state:blocked` items for resolution

**Assigning Work:**

```bash
# Assign IC to ready Issue
gh issue edit <issue-id> --assignee @ic-username
# Issue auto-transitions to state:in-progress
```

**Tracking Progress:**

- Monitor board daily
- Identify blockers early
- Facilitate unblocking (route to right person)

**Daily Standup:**

- What moved to Done yesterday?
- What's blocked today?
- What's entering In Progress today?

---

### As an Implementer (IC)

**Morning (5 min):**

1. Check assigned Issues in `state:in-progress`
2. Review PR feedback from yesterday

**Starting Work:**

```bash
# 1. Read success criteria line-by-line
gh issue view <issue-id>

# 2. Create feature branch (per Rule 07)
git checkout -b feature/<issue-id>-<slug>

# 3. Implement minimal solution
# 4. Add tests for EACH criterion
# 5. Update documentation
```

**Opening PR:**

```bash
# Opens PR, auto-transitions Issue to state:in-review
gh pr create --title "feat: <description> (Closes #<issue-id>)" \
  --body "Closes #<issue-id>

## Evidence Mapping
| Criterion | Test | Location | Status |
|-----------|------|----------|--------|
| ... | ... | ... | ✅ |"
```

**Responding to Feedback:**

- Address review comments
- Update PR
- Re-request review from same reviewers

---

### As a Reviewer

**Morning (15 min):**

1. Check auto-assigned PRs (you'll get notified)
2. Prioritize PRs by age (oldest first)

**Reviewing PRs:**

- Check code quality, tests, documentation
- Verify evidence mapping complete
- Ensure all acceptance criteria addressed

**Approval:**

```bash
# Approve if DoD satisfied
gh pr review <pr-number> --approve --body "LGTM. Evidence mapping complete, tests passing."

# Request changes if DoD not satisfied
gh pr review <pr-number> --request-changes --body "Please add test for criterion 3."
```

**Review SLA:** < 24 hours for assigned PRs

---

### As a CODEOWNER

**Morning (10 min):**

1. Check PRs with all approvals + CI green
2. Review merge queue

**Final Review:**

- Verify NOT the PR author (segregation of duties)
- Verify at least 1 reviewer approved
- Verify all CI checks passing
- Verify PR links to exactly one Story

**Merging:**

```bash
# Squash merge (per Rule 13)
gh pr merge <pr-number> --squash --delete-branch

# Issue auto-transitions to state:done
```

**Merge Criteria:**

- 2 approvals for `main` (Reviewer + CODEOWNER)
- 1 approval for `develop`
- All CI checks green
- No unresolved review comments

---

### As DevOps

**After Merge:**

1. Check `state:done` items on board
2. Identify items for next release

**Deploying:**

```bash
# 1. Create release
gh release create v1.2.0 --title "Release 1.2.0" --notes "Fixes #123, #124"

# 2. Deploy to production
# (your deployment process)

# 3. Mark Issues as released
gh issue edit <issue-id> --add-label "state:released" --remove-label "state:done"
```

**Release Checklist:**

- All `state:done` items deployed
- Release notes reference closed Issues
- Issues transitioned to `state:released`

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
