# Rule 13: GitHub Workflow Integration

**Purpose:** Define how GitHub Issues, Pull Requests, and Projects work together to implement the space_framework state machine with role-based routing.

**Enforcement:** GitHub Actions (70-enforcement/18-github-workflow.yml)

---

## Summary

GitHub Issues are the **single source of truth** for work item state. Projects visualize this state. PRs are linked artifacts that drive state transitions. This rule defines how these three GitHub primitives orchestrate the workflow.

## Core Principles

### Principle 1: Issue State is Source of Truth

```
GitHub Issue (with state:* label) = CANONICAL STATE
    ↓
GitHub Project (columns) = VISUALIZATION of state
    ↓
Pull Request = STATE TRANSITION DRIVER
```

**Never update Project status independently** - it should always reflect the Issue's `state:*` label.

### Principle 2: One Issue, One PR (1:1 Linking)

- Each PR links to **exactly one** Issue via `Closes #<issue-id>` (per Rule 04)
- Each Issue in `state:in-progress` should have **exactly one** active PR
- Multiple PRs for same Issue indicates improper scope (Issue should be split)

### Principle 3: Role-Based Routing

Work is routed to roles automatically based on:

- Issue type (`type:*` label)
- File paths changed (CODEOWNERS)
- Current state (`state:*` label)
- Expertise tags (future enhancement)

---

## GitHub Issues Workflow

### Idea Origination

Ideas can be initiated by multiple roles depending on work type:

- **Client** → Business features, customer requests, product enhancements
- **Product Owner (PO)** → Product improvements, feature refinements, backlog items
- **Engineering Manager (EM)** → Technical debt, refactoring, infrastructure, tooling improvements
- **Architect** → Architectural spikes, research, proof-of-concepts

All ideas start in `state:idea` and require approval to proceed.

### State Transitions via Labels

All state transitions happen by changing the `state:*` label on the Issue.

| Current State       | Action               | New State           | Triggered By                            | GitHub Automation              |
| ------------------- | -------------------- | ------------------- | --------------------------------------- | ------------------------------ |
| `state:idea`        | Stakeholder approves | `state:approved`    | Client, PO, EM, or Architect adds label | Auto-comment with next steps   |
| `state:approved`    | PO/Arch validate     | `state:ready`       | PO or Architect adds label              | Auto-notify PM for assignment  |
| `state:ready`       | PM assigns IC        | `state:in-progress` | Assignment event                        | Auto-create branch protection  |
| `state:in-progress` | IC opens PR          | `state:in-review`   | PR linked to Issue                      | Auto-assign reviewers          |
| `state:in-review`   | Reviewer/CO merges   | `state:done`        | PR merge event                          | Auto-update label, close Issue |
| `state:done`        | DevOps deploys       | `state:released`    | Manual label change                     | Auto-comment with release info |

### Assignment Rules

| State               | Assignee          | Meaning                         |
| ------------------- | ----------------- | ------------------------------- |
| `state:idea`        | Client, PO, or EM | Originator of the idea          |
| `state:approved`    | PO or Architect   | Grooming/validating feasibility |
| `state:ready`       | PM                | Responsible for assignment      |
| `state:in-progress` | IC (Implementer)  | Building the solution           |
| `state:in-review`   | IC (author)       | Responding to feedback          |
| `state:done`        | DevOps            | Deploying to production         |
| `state:released`    | Unassigned        | Terminal state                  |

**Rule:** Issue assignee reflects **current responsible party**, not entire team.

### Label Management

**Required Labels (enforced):**

- Exactly one `type:*` label (idea/epic/story/task)
- Exactly one `state:*` label (current workflow state)

**Optional Labels:**

- `epic:<name>` - Links Story/Task to parent Epic
- `priority:high|medium|low` - Urgency indicator
- `area:<component>` - Technical area affected
- `blocked-by:<reason>` - Blocker context (use with `state:blocked`)

---

## Pull Request Workflow

### PR Creation

**Template:** Use `50-templates/05-pull-request.md`

**Required Elements:**

```markdown
Closes #<issue-id>

## Evidence Mapping

| Criterion    | Test      | Location  | Status  |
| ------------ | --------- | --------- | ------- |
| [from Story] | test_name | path:line | ✅ PASS |
```

**Naming Convention:**

- Title: `[#<issue-id>] Brief description matching Story title`
- Branch: `feature/<issue-id>-<slug>` (per Rule 07)

### Review Routing (Automatic)

PR reviews are assigned automatically based on:

#### 1. Role-Based Routing

| Role          | When Assigned                              | Approval Authority                       |
| ------------- | ------------------------------------------ | ---------------------------------------- |
| **Architect** | Always (for technical review)              | Advisory (not blocking)                  |
| **Reviewer**  | Always (code quality)                      | **REQUIRED** (blocking)                  |
| **PenTester** | Security-sensitive files (see paths below) | **REQUIRED** (blocking)                  |
| **CODEOWNER** | Protected paths (via CODEOWNERS file)      | **REQUIRED** (blocking, merge authority) |

**Security-Sensitive Paths:**

```
.github/**
**/deploy/**
**/infra/**
**/security/**
**/auth/**
**/*secret*
**/*credential*
```

#### 2. CODEOWNERS-Based Routing

CODEOWNERS file maps paths to GitHub users/teams:

```
# Example CODEOWNERS
* @nsin08                          # Default: CODEOWNER reviews all
/docs/ @tech-writer                # Docs require tech writer
/src/api/ @backend-lead @reviewer  # API changes need backend lead + reviewer
/.github/ @devops @codeowner       # Workflow changes need DevOps + CODEOWNER
```

**Enforcement:** Branch protection requires CODEOWNER approval before merge (per Rule 06).

#### 3. Approval Requirements by Branch

| Branch Pattern | Required Approvals | Who Can Approve       |
| -------------- | ------------------ | --------------------- |
| `main`         | 2                  | Reviewer + CODEOWNER  |
| `develop`      | 1                  | Reviewer or CODEOWNER |
| `release/*`    | 2                  | Reviewer + CODEOWNER  |
| `hotfix/*`     | 1                  | CODEOWNER (emergency) |
| `feature/*`    | 1                  | Reviewer              |

### PR Lifecycle

```
1. IC opens PR → Auto-transition Issue to state:in-review
2. GitHub Actions auto-assign reviewers (based on routing rules above)
3. CI runs (tests, linting, security scans)
4. Reviewers approve or request changes
   - If changes requested → IC updates PR, reviewers re-review
5. All approvals obtained + CI green → Reviewer or CODEOWNER eligible to merge
6. Reviewer/CODEOWNER merges → Auto-transition Issue to state:done
7. Branch auto-deleted
```

### Merge Policy

- **Merge method:** Squash merge only (keeps history clean)
- **Commit message:** Auto-generated from PR title
- **Branch deletion:** Automatic after merge

---

## GitHub Projects Integration

### Project Setup

**Recommended:** One Project per team/initiative.

**Columns (map to states):**

| Column Name    | Maps to State Label(s)           | Purpose                        |
| -------------- | -------------------------------- | ------------------------------ |
| 📋 Backlog     | `state:idea`, `state:approved`   | Ideas pending validation       |
| ✅ Ready       | `state:ready`                    | Validated, awaiting assignment |
| 🚧 In Progress | `state:in-progress`              | Active development             |
| 👀 In Review   | `state:in-review`                | PR open, under review          |
| ✅ Done        | `state:done`                     | Merged, awaiting release       |
| 🚀 Released    | `state:released`                 | Deployed to production         |
| 🚫 Blocked     | `state:blocked`, `state:on-hold` | Work paused                    |

**Automation Rules:**

```yaml
# Auto-move cards based on label changes
- When state:ready label added → Move to "Ready" column
- When state:in-progress label added → Move to "In Progress" column
- When state:in-review label added → Move to "In Review" column
- When Issue closed + state:done → Move to "Done" column
- When state:released label added → Move to "Released" column
```

### Custom Fields (Optional)

| Field Name   | Type                  | Purpose           |
| ------------ | --------------------- | ----------------- |
| Story Points | Number                | Estimation        |
| Sprint       | Iteration             | Sprint assignment |
| Priority     | Single Select (H/M/L) | Urgency           |
| Epic         | Text                  | Parent Epic link  |

### Views (Recommended)

1. **Kanban Board** - Default view, grouped by state
2. **Backlog Table** - All `state:idea` and `state:approved` items
3. **Current Sprint** - Filter by Sprint field
4. **Blocked Items** - Filter by `state:blocked` label
5. **Release Roadmap** - Timeline view by Sprint

---

## Milestone vs Board Usage

### Use Milestones For:

- **Release planning** (e.g., "v1.2.0 Release")
- **Time-boxed initiatives** (e.g., "Q1 2026 Security Hardening")
- **Epic-level tracking** (e.g., "Authentication Redesign")

### Use Boards For:

- **Day-to-day workflow visualization**
- **Sprint execution tracking**
- **Team capacity management**
- **Blocker identification**

**Rule:** Milestones = **WHAT** and **WHEN**. Boards = **WHO** and **STATUS**.

---

## Auto-Assignment Workflows

### Trigger 1: Issue Labeled `state:ready`

```yaml
- Notify PM: '@<pm-username> This issue is ready for assignment'
- If DoR satisfied: Suggest IC based on area label
- If DoR not satisfied: Block transition, comment with missing criteria
```

### Trigger 2: Issue Assigned to IC

```yaml
- Transition to state:in-progress
- Post comment with implementation checklist
- Create branch protection rule for expected feature branch
```

### Trigger 3: PR Opened with "Closes #<issue>"

```yaml
- Verify Issue is in state:in-progress
- Transition Issue to state:in-review
- Auto-assign reviewers based on:
  1. CODEOWNERS for changed paths
  2. Architect (always)
  3. PenTester (if security-sensitive paths)
- Post comment: "Auto-assigned reviewers: @user1, @user2"
```

### Trigger 4: PR Merged

```yaml
- Transition Issue to state:done
- Close Issue
- Delete feature branch
- Post comment: 'Merged by @<codeowner>. Ready for release.'
```

### Trigger 5: Release Created

```yaml
- Find all Issues with state:done in Milestone
- Transition to state:released
- Post comment on each: 'Released in <release-tag>'
```

---

## Workflow by Role

### Client

- **Creates** Issues using Idea template (business features, customer requests)
- **Can approve** ideas by adding `state:approved` label (approval authority)
- **Reviews** completed work in `state:done`

### Product Owner (PO)

- **Creates** Issues using Idea template (product improvements, feature refinements)
- **Refines** Ideas into Epics/Stories
- **Can approve** ideas by adding `state:approved` label (approval authority)
- **Ensures** DoR satisfied before `state:ready`

### Architect

- **Validates** feasibility of `state:approved` items
- **Can approve** ideas by adding `state:approved` label (approval authority)
- **Reviews** all PRs (advisory, non-blocking)
- **Adds** `state:ready` label after validation

### Engineering Manager (EM)

- **Creates** Issues using Idea template (technical debt, refactoring, infrastructure improvements)
- **Can approve** ideas by adding `state:approved` label (approval authority)
- **Coordinates** technical initiatives with PM/Architect

### Project Manager (PM)

- **Assigns** `state:ready` Issues to ICs
- **Tracks** progress on Project board
- **Escalates** blockers

### Implementer (IC)

- **Opens** PR when implementation complete
- **Responds** to review feedback
- **Updates** tests/docs per DoD

### Reviewer

- **Reviews** code quality, tests, docs
- **Approves** or requests changes
- **Blocks** merge if DoD not satisfied

### PenTester

- **Reviews** security-sensitive PRs
- **Approves** or requests security fixes
- **Blocks** merge if vulnerabilities found

### CODEOWNER

- **Final review** before merge
- **Merges** PR (exclusive authority)
- **Cannot** merge own PRs (segregation of duties)

### DevOps

- **Creates** releases from `state:done` Issues
- **Deploys** to production
- **Updates** Issues to `state:released`

---

## Exception Handling

### Emergency Hotfix

```
1. Create Issue with type:task, label as state:in-progress
2. Create hotfix/<issue-id>-<slug> branch
3. Open PR targeting release/* or main
4. Require 1 CODEOWNER approval (expedited)
5. Merge → Immediate deployment
6. Post-incident: Document in Issue, create follow-up Story if needed
```

### Blocked Work

```
1. Add state:blocked label
2. Add blocked-by:<reason> label
3. Add comment explaining blocker
4. Remove IC assignment
5. When resolved: Remove blocked labels, re-assign IC
```

### Rework (Changes Requested)

```
1. PR stays open
2. Issue remains state:in-review
3. IC updates PR (review comments addressed)
4. Reviewers re-review (same approvers required)
```

---

## Enforcement

See: `70-enforcement/18-github-workflow.yml`

**Automated Checks:**

- Issue has exactly one `type:*` and one `state:*` label
- PR links to exactly one Issue
- PR has required reviewers assigned
- State transitions follow allowed paths (per Rule 01)
- CODEOWNER is not PR author
- All required approvals obtained before merge

**Audit Trail:**

- All state transitions logged
- Review assignments logged
- Merge authority logged

---

## Success Metrics

| Metric                    | Target                          | Measurement             |
| ------------------------- | ------------------------------- | ----------------------- |
| **Label compliance**      | 100% Issues have type + state   | Audit workflow          |
| **PR linking**            | 100% PRs link to Issue          | PR validation workflow  |
| **Auto-routing accuracy** | 95% correct reviewer assignment | Manual audit            |
| **Cycle time**            | < 5 days (Ready → Done)         | Project insights        |
| **Blocker resolution**    | < 2 days (Blocked → Unblocked)  | Label duration tracking |

---

**Rule ID:** 13-GITHUB-WORKFLOW  
**Severity:** MANDATORY  
**Navigation:** [Rules Index](00-index.md) | [← Rule 12](12-label-taxonomy.md) | [↑ Framework Home](../README.md)
