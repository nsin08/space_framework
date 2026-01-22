# Slash Commands: Role, Workflow & Template Integration

**Document**: Complete guide for integrating `/commands` with space_framework roles, workflows, and templates  
**Status**: Phase 1 - Foundation  
**Audience**: Framework developers, role guides, template managers  
**Last Updated**: January 2026

---

## Table of Contents

1. [Role Integration](#role-integration)
2. [Workflow Integration](#workflow-integration)
3. [Template Integration](#template-integration)
4. [Implementation Checklist](#implementation-checklist)
5. [Quick Reference](#quick-reference)

---

## Role Integration

### Overview

Each of the 6 space_framework roles has distinct `/command` permissions and usage patterns. Role guides in `10-roles/` explicitly show which commands are available and when to use them.

### 1. Product Owner (PM) Role

**File**: `10-roles/02-product-owner.md`

**Command Scope**: Planning, approval, state transitions, estimation

**Key Commands**:
| Command | Purpose | When |
|---------|---------|------|
| `/help` | View available commands | Anytime |
| `/status` | Check issue progress | Before decisions |
| `/approve-idea` | Approve backlog items | After DoR validation |
| `/ready` | Move to Ready state | Before assigning |
| `/in-progress` | Track work start | When implementation begins |
| `/assign @user` | Assign to implementer | Distribute work |
| `/label label1 label2` | Apply categorization labels | Organize backlog |
| `/milestone name` | Set release target | Plan releases |
| `/estimate points` | Set story points | Capacity planning |
| `/move column` | Update board position | Track progress |

**Integration Example**:
```markdown
## Daily Standup Workflow

1. Check issues: `/status` on high-priority items
2. Approve new ideas: `/approve-idea` (if DoR met)
3. Assign ready items: `/assign @implementer` 
4. Update estimates: `/estimate 5` (if needed)
5. Move board: `/move In Progress`

## Release Planning

1. View milestone issues: `/status` 
2. Set estimates: `/estimate 8`
3. Assign to team: `/assign @team`
4. Move to Release: `/milestone v1.0`
```

---

### 2. Architect Role

**File**: `10-roles/04-architect.md`

**Command Scope**: Design approval, review, quality gates

**Key Commands**:
| Command | Purpose | When |
|---------|---------|------|
| `/help` | View available commands | Anytime |
| `/status` | Review technical state | Design review |
| `/approve-idea` | Approve technical design | After architecture review |
| `/request-review @reviewer` | Request design review | After detailed design |
| `/cc @user` | Add to discussion | Collaborate on design |

**Integration Example**:
```markdown
## Architecture Review Process

1. Review proposal: `/status` on issue
2. Request peer review: `/request-review @arch2`
3. Approve design: `/approve-idea` (moves to Approved)
4. Add to review channel: `/cc @design-team`

## Design Validation

When /ready executed:
- System auto-validates architecture rules
- Checks "architectural review" label present
- Confirms Architect approval recorded
```

---

### 3. Implementer Role

**File**: `10-roles/05-implementer.md`

**Command Scope**: Work state tracking, peer review requests, commit validation

**Key Commands**:
| Command | Purpose | When |
|---------|---------|------|
| `/help` | View available commands | Anytime |
| `/status` | Check issue details | Work planning |
| `/in-progress` | Mark work started | Begin implementation |
| `/request-review @reviewer` | Request code review | PR ready |
| `/cc @user` | Add collaborators | Team coordination |
| `/commit` | Validate commit message | Pre-commit hook |
| `/label label` | Self-apply labels (limited) | Categorize own work |

**Integration Example**:
```markdown
## Implementation Workflow

1. Check issue: `/status` (verify acceptance criteria)
2. Start work: `/in-progress`
3. Create PR with evidence mapping
4. Request review: `/request-review @reviewer`
5. Pre-commit validation: `/commit` (checks message format)

## Commit Message Validation

Before: `git commit -m "fix bug"`
After:  
```bash
/commit
❌ Error: Commit message must reference issue: #30
✅ Correct: "Fix validation bug (#30)"
```
```

---

### 4. Reviewer Role

**File**: `10-roles/06-reviewer.md`

**Command Scope**: PR validation, evidence verification, quality gates

**Key Commands**:
| Command | Purpose | When |
|---------|---------|------|
| `/help` | View available commands | Anytime |
| `/status` | Review PR state | Code review |
| `/request-review @reviewer` | Escalate to another reviewer | Complex code |
| `/review` | Validate PR against DoD | Before merge |
| `/cc @user` | Add stakeholders | Complex reviews |

**Integration Example**:
```markdown
## Code Review Workflow

1. Check PR: `/status` (see title, issue link, evidence)
2. Review evidence: Evidence mapped to acceptance criteria
3. Validate Definition of Done: `/review`
   - Confirms all CI passing
   - Confirms acceptance criteria met
   - Maps evidence correctly
   - Validates PR hygiene (Rule 08)
4. If issues: Request changes
5. If approved: Recommend `/done` to CodeOwner

## /review Validation Checklist

When you run `/review`, system auto-validates:
- ✅ All CI checks passing
- ✅ PR title follows naming (Rule 08)
- ✅ Description complete + issue linked (Rule 04)
- ✅ Commits linked to acceptance criteria
- ✅ Code review guidelines met
- ✅ Tests added/updated
```

---

### 5. CodeOwner Role

**File**: `10-roles/09-codeowner.md`

**Command Scope**: All commands (full access to state machine, release control, security gates)

**Key Commands**:
| Command | Purpose | When |
|---------|---------|------|
| `/help` | View available commands | Anytime |
| `/status` | Check any issue/PR state | Oversight |
| `/approve-idea` | Approve items | Gate keeping |
| `/ready` | Move items to Ready | Unblock work |
| `/request-review @reviewer` | Route to reviewers | Quality control |
| `/done` | Complete issue/PR | Final approval |
| `/release` | Move to Released state | Deployment gate |
| `/move column` | Update board | Track progress |
| `/lock` | Lock discussion | Prevent conflicts |
| `/deploy` | **CRITICAL**: Only CodeOwner role | Production deployment |

**Integration Example**:
```markdown
## CodeOwner Responsibilities

### Daily: Unblock Team
- Check `/status` on blocked items
- Run `/ready` if dependencies resolved
- Run `/in-progress` if waiting for work

### Review Gate: Ensure Quality
- Request reviews: `/request-review @senior`
- Validate evidence: Confirm all criteria mapped
- Run `/done` only when ready

### Release Control: Production Safety
- Gate: Only CodeOwner can `/deploy`
- **Audit trail**: Every `/deploy` logged with actor + timestamp
- **Rollback ready**: Release workflow captures state

## /deploy Command (CodeOwner ONLY)

When you run:
```
/deploy main v1.2.0
```

System:
1. Validates you are CodeOwner (GitHub Teams check)
2. Confirms all CI passing
3. Creates GitHub Release
4. Tags commit: v1.2.0
5. Triggers deployment automation
6. Logs audit entry: `[2026-01-22 14:35] @nsin08 /deploy main v1.2.0 SUCCESS`
```

---

### 6. DevOps Role

**File**: `10-roles/07-devops.md`

**Command Scope**: Deployment, infrastructure, release management

**Key Commands**:
| Command | Purpose | When |
|---------|---------|------|
| `/help` | View available commands | Anytime |
| `/status` | Check deployment status | Monitor |
| `/release` | Move to Released | After deployment |
| `/deploy` | Trigger deployment | With CodeOwner approval |
| `/move column` | Update board | Release progress |

**Integration Example**:
```markdown
## Deployment Workflow

1. Check release readiness: `/status` on release issue
2. Validate all PRs merged: Use project board filtering
3. Deploy to staging: `/deploy staging`
4. Run smoke tests
5. Deploy to production: `/deploy main` (requires CodeOwner approval)
6. Mark released: `/release`

## Release State Machine

Ready → [DevOps: /deploy] → In Deployment → [DevOps: /release] → Released

Automated gates:
- ✅ All issues closed
- ✅ All PRs merged to main
- ✅ Release notes generated
- ✅ No unresolved security issues
```

---

## Workflow Integration

### Overview

Slash commands are integrated into 4 core workflows:
1. **Issue Workflow** (Idea → Released)
2. **Pull Request Workflow** (Draft → Merged)
3. **Review Workflow** (Pre-review → Reviewed)
4. **Release Workflow** (Ready → Released)

Each workflow has designated command triggers and validation gates.

---

### Issue Workflow (Idea → Released)

**GitHub Automation**: `70-enforcement/12-epic-story-tracking.yml`

```
Idea Created by Contributor
  ↓
  Template: 50-templates/03-story.md provides structure
  Issue contains: User story, acceptance criteria, DoR checklist
  
  ↓ [PM or Contributor adds details]
  
  Issue Updated
  ↓
  Automated validation: DoR checklist reviewed
  
  ↓ [When DoR complete, user runs]
  
/ready
  ↓ 
  Workflow: 70-enforcement/02-enforce-artifact-linking.yml
  Validation:
    - Confirm DoR checklist all checked
    - Confirm acceptance criteria present
    - Confirm epic linked (if story)
  ↓ Success:
    - Label added: status:ready
    - Label removed: status:approved
    - Comment: "Ready for implementation ✅"
  
  ↓ [PM assigns to implementer]
  
/assign @alice
  ↓
  Assignee set to Alice (Implementer)
  Label added: owner:alice
  
  ↓ [Alice begins work]
  
/in-progress
  ↓
  Label added: status:in-progress
  Comment: "Alice started work 🚀"
  
  ↓ [Alice creates PR with evidence mapping]
  
PR Created (Closes #30)
  ↓
  Template: 50-templates/05-pull-request.md
  PR contains: Evidence mapping to criteria
  
  ↓ [Reviewer validates]
  
/review
  ↓
  Workflow: 70-enforcement/06-pr-validation.yml
  Validation:
    - All CI passing
    - Evidence properly mapped (Rule 04)
    - All acceptance criteria addressed
    - Definition of Done checklist complete
  ↓ Success:
    - Label added: review:validated
    - Comment: "PR meets Definition of Done ✅"
  
  ↓ [CodeOwner approves]
  
/done
  ↓
  Issue state: In Review → Done
  PR merged to main
  Issue label: status:done
  Comment: "Issue complete ✅"
  
  ↓ [DevOps releases in next batch]
  
/release
  ↓
  Issue state: Done → Released
  Tag created: v1.2.0
  Release notes generated
  Notification sent to stakeholders
```

**Commands Used**: `/ready`, `/assign`, `/in-progress`, `/review`, `/done`, `/release`  
**Validation Gates**: DoR (before /ready), DoD (before /done), Release readiness (before /release)

---

### Pull Request Workflow

**GitHub Automation**: `70-enforcement/06-pr-validation.yml`

```
PR Created
  ↓
  Template auto-populates: 50-templates/05-pull-request.md
  User fills: Description, evidence mapping, linked issue
  
  ↓ [Template includes]
  "Before merge, run: /review"
  
  ↓ [Assignees + Reviewers set]
  
Automated Checks Run
  ├─ Lint checks
  ├─ Unit tests
  ├─ Integration tests
  └─ Security scans
  
  ↓ [Reviewer checks evidence mapping]
  
/review (by @reviewer)
  ↓
  Workflow: 70-enforcement/06-pr-validation.yml
  Validation:
    - PR title follows convention: [type] description (#issue)
    - Description complete + issue linked
    - Evidence mapped to acceptance criteria
    - All commits linked to criteria
    - All CI checks passing
    - Code review guidelines met
  ↓ Success:
    - Label added: review:ready-to-merge
    - Comment posts validation summary
  
  ↓ [CodeOwner approves PR]
  
CodeOwner Review
  ├─ Checks review validation: review:ready-to-merge label present
  ├─ Verifies no conflicts with main
  ├─ Confirms all required approvals
  
  ↓ [When ready to merge]
  
/done (by @codeowner)
  ↓
  Workflow: 70-enforcement/03-enforce-approval-gates.yml
  Actions:
    - Merge PR to main (squash commit)
    - Close linked issue(s)
    - Move linked issues to Done
    - Tag issue as released (if in release milestone)
    - Post merge notification
  
  ↓ [PR merged + issue closed]
```

**Commands Used**: `/review`, `/done`  
**Critical Gates**: Evidence validation (in /review), CodeOwner approval

---

### Review Workflow (Pre-review → Reviewed)

**GitHub Automation**: `70-enforcement/06-pr-validation.yml`

```
Implementer: "This PR is ready for review"
/request-review @reviewer
  ↓
  Workflow: Assign reviewer (if not already set)
  Comment: "@reviewer requested to review this PR"
  
  ↓ [Reviewer receives notification]
  
Reviewer: Start Code Review
  ├─ Read PR title + description
  ├─ Review evidence mapping (Rule 04)
  ├─ Check acceptance criteria addressed
  ├─ Verify tests added/updated
  
  ↓ [Reviewer checks all gates]
  
/review (by @reviewer)
  ↓
  Comprehensive Validation:
    ✅ PR Title: Matches convention
    ✅ Description: Issue linked + evidence present
    ✅ Evidence: All criteria mapped to commits/files
    ✅ Commits: Descriptive messages, issue references
    ✅ Tests: Added/updated for changes
    ✅ CI/CD: All checks passing
    ✅ Code Quality: Linting passed, no warnings
    ✅ Definition of Done: Checklist complete
  
  ↓ [If validation fails]
  
  Comment: "❌ PR Validation Failed"
  Reason: "Evidence incomplete for criterion 2"
  Action: "Add commit 8f3a2b mapping criterion 2"
  
  ↓ [If validation succeeds]
  
  Comment: "✅ PR Ready for Merge"
  Summary: All criteria met, evidence validated
  Label added: review:ready-to-merge
  Label added: review:validated
  
  ↓ [Reviewer submits approval]
  
GitHub: PR Approved
  ├─ Review comment posted
  ├─ Approval recorded
  ├─ CodeOwner receives notification
  
  ↓ [CodeOwner can now merge]
```

**Commands Used**: `/request-review`, `/review`  
**Critical Validation**: /review command validates against Rule 08 (PR Hygiene) + Definition of Done

---

### Release Workflow (Ready → Released)

**GitHub Automation**: `70-enforcement/10-release-automation.yml`

```
Release Planning: PM creates Release Issue
  ├─ Title: "Release v1.2.0"
  ├─ Description: Features, fixes, known issues
  ├─ Milestone: v1.2.0 (all issues linked)
  
  ↓ [PM adds to board: Release Queue]
  
Release Coordination
  PM & DevOps: Check milestone readiness
  ├─ All issues in milestone: In Done state ✅
  ├─ All PRs merged: Check main branch ✅
  ├─ Release notes: Draft created ✅
  ├─ Security: No open vulnerabilities ✅
  
  ↓ [When all gates passed]
  
DevOps: Prepare Deployment
/status (on release issue)
  ↓
  Shows: Milestone progress, linked issues, merge status
  
DevOps: Deploy to Staging
/deploy staging
  ↓
  Workflow: Deploy to staging environment
  Actions:
    - Pull latest main
    - Run database migrations
    - Deploy code
    - Run smoke tests
  
  ↓ [After successful staging deployment]
  
DevOps: Deploy to Production
/deploy main v1.2.0
  ↓ 
  Workflow: 70-enforcement/10-release-automation.yml
  Pre-deployment validation:
    ✅ All issues in milestone: Done state
    ✅ All PRs merged: No pending changes
    ✅ Security: No open issues
    ✅ CI/CD: All checks passing
  
  Actions:
    - Create git tag: v1.2.0
    - Push tag to remote
    - Create GitHub Release
    - Post release notes
    - Trigger CD pipeline
    - Deploy to production
  
  ↓ [After deployment successful]
  
DevOps: Mark Released
/release
  ↓
  Actions:
    - Set issue state: Released
    - Add label: status:released
    - Close release issue
    - Send notification to stakeholders
    - Archive release issue
  
  ↓ [Release complete ✅]
```

**Commands Used**: `/status`, `/deploy`, `/release`  
**Critical Gates**: All milestone issues Done, all PRs merged, no security issues

---

## Template Integration

### Overview

Templates in `50-templates/` guide users to use `/commands` at appropriate workflow steps. Each template includes:
1. **Inline guidance** ("Next: Run /ready when...")
2. **Template-specific checklist** (referencing /help for command details)
3. **Links to role guides** (10-roles/) for command access questions

---

### Story Template (50-templates/03-story.md)

```markdown
---
name: Story
about: A deliverable user-facing feature
---

## User Story

As a [role], I want [feature], so that [benefit]

## Acceptance Criteria

- [ ] Criterion 1
- [ ] Criterion 2
- [ ] Criterion 3

## Definition of Ready

Ensure this story is ready for implementation:

- [ ] User story is clear and testable
- [ ] Acceptance criteria are specific and measurable
- [ ] Dependencies identified and listed
- [ ] Acceptance criteria linked to technical tasks (if applicable)
- [ ] Designer/Architect has reviewed (if applicable)
- [ ] Estimated story points assigned
- [ ] Epic linked (if part of epic)

**Next**: When all items checked, run in a comment:
```
/ready
```

This validates the Definition of Ready automatically. See `/help /ready` for details.

## Definition of Done

This story is complete when:

- [ ] Code written and committed to feature branch
- [ ] Unit tests written and passing
- [ ] Code reviewed by peer (see Rule 06)
- [ ] Integration tests passing
- [ ] Definition of Done validated
- [ ] Merged to main branch
- [ ] Deployed to production

**Before closing**, run:
```
/review
```

Then CodeOwner confirms:
```
/done
```

See `/help /review` and `/help /done` for details.

## Estimation

Story points estimate effort:
- **Hint**: Start with small estimates (1-3 points)
- **Update**: As you learn more, run `/estimate new-points`
- **Adjust**: If scope changes, discuss and re-estimate

Set initial estimate:
```
/estimate 5
```

## Labels

Auto-applied based on type:
- `type:story` (applied automatically)
- `epic:authentication` (if part of epic)
- `status:idea` (initial)
- `status:approved` (after /approve-idea)
- `status:ready` (after /ready)
- `status:in-progress` (after /in-progress)
- `status:in-review` (when PR created)
- `status:done` (after /done)
- `status:released` (after /release)

See Rule 12 (Label Taxonomy) for complete label list.
```

**Integration Points**:
- Guidance: "Next: Run /ready when all items checked"
- Validation: /ready validates entire DoR checklist
- Support: "/help /ready" links to command documentation
- Labels: Explains auto-applied labels from /commands

---

### Pull Request Template (50-templates/05-pull-request.md)

```markdown
---
name: Pull Request
about: Code changes with evidence mapping
---

## Linked Issue

Closes #[issue number]

Resolves #30 - Implementation of Feature X

## Description

Brief summary of changes:
- Change 1: Added validation for...
- Change 2: Refactored auth logic...
- Change 3: Updated tests for...

## Evidence Mapping (Rule 04)

Map each commit to acceptance criteria:

| Acceptance Criterion | Commit(s) | Files |
|----------------------|-----------|-------|
| Criterion 1 | 8f3a2b | src/auth.ts |
| Criterion 2 | c1d4ef, a9b2c3 | src/auth.ts, tests/ |
| Criterion 3 | 5e6f7g | src/ui/login.tsx |

## Testing

- [ ] Added/updated unit tests
- [ ] All unit tests passing
- [ ] Added/updated integration tests
- [ ] All integration tests passing
- [ ] Manual testing completed (describe)
- [ ] No console errors or warnings

## Code Quality

- [ ] Code follows style guidelines (ESLint)
- [ ] Added documentation for complex logic
- [ ] No code commented-out
- [ ] Refactored duplicate code

## Definition of Done

Before merge, validate this PR against Definition of Done:

```
/review
```

This auto-validates:
- ✅ All CI checks passing
- ✅ Code review completed  
- ✅ Evidence properly mapped (Rule 04)
- ✅ Definition of Done requirements met
- ✅ PR hygiene (Rule 08) checklist

**Result**: If `/review` succeeds, label `review:ready-to-merge` is added.

**Then**: CodeOwner runs:
```
/done
```

This merges PR, closes linked issue, and marks as released.

See `/help /review` and `/help /done` for details.

## Deployment Impact

- [ ] Database migrations: Yes/No (describe)
- [ ] Environment variables: Yes/No (list)
- [ ] Dependencies added: Yes/No (list)
- [ ] Breaking changes: Yes/No (describe)

## Security

- [ ] No secrets in code
- [ ] No SQL injection risks
- [ ] No XSS vulnerabilities
- [ ] Validated user inputs
- [ ] Appropriate access controls

## Performance

- [ ] No performance regressions
- [ ] Optimized queries/loops
- [ ] No memory leaks

See Rule 11 (Security Gate) for checklist.

## Linked Documents

- 50-templates/05-pull-request.md: This template
- 20-rules/08-pr-hygiene.md: PR standards
- 20-rules/04-artifact-linking.md: Evidence rules
- 10-roles/06-reviewer.md: Reviewer /review checklist
```

**Integration Points**:
- Guidance: "Before merge, validate: /review"
- Validation: /review validates all 4 gates
- Support: "/help /review" links to command documentation
- Evidence: Template structure aligns with Rule 04 (Artifact Linking)

---

### Release Checklist Template (50-templates/release-checklist.md)

```markdown
---
name: Release
about: Prepare and execute a release
---

## Release Information

- **Version**: v1.2.0
- **Release Date**: 2026-02-15
- **Release Manager**: @nsin08
- **Milestone**: [v1.2.0](link to milestone)

## Pre-Release Checklist

- [ ] All issues in milestone: Closed
- [ ] All PRs to main: Merged
- [ ] Release notes: Drafted
- [ ] Security review: Completed (Rule 11)
- [ ] Performance check: Completed
- [ ] Database migrations: Tested
- [ ] Rollback plan: Documented

## Release Commands

When ready to deploy, DevOps executes:

### 1. Check Readiness
```
/status
```
Shows: Issues closed, PRs merged, release state

### 2. Deploy to Staging
```
/deploy staging
```
Actions:
- Pulls latest main
- Runs database migrations
- Deploys code
- Runs smoke tests

Wait for: ✅ All checks passing

### 3. Deploy to Production
```
/deploy main v1.2.0
```
Actions:
- Creates git tag: v1.2.0
- Creates GitHub Release
- Deploys to production
- Posts release notes

Wait for: ✅ Deployment successful

### 4. Mark Released
```
/release
```
Actions:
- Marks all issues: Released
- Closes release issue
- Sends notifications

## Post-Release

- [ ] Verify production deployment
- [ ] Monitor error rates
- [ ] Check performance metrics
- [ ] Communicate to stakeholders
- [ ] Archive release notes

See Rule 10 (Release Automation) for full workflow.
```

---

## Implementation Checklist

### Phase 1: Documentation (This Document)

- [x] Create role integration section (10-roles/)
- [x] Create workflow integration section (Issue, PR, Review, Release)
- [x] Create template integration section (Story, PR, Release)
- [x] Add this integration guide (30-commands/03-*)

### Phase 2: Role Guide Updates (10-roles/)

**For each role file, add section**:
```markdown
## Slash Commands Reference

| Command | Purpose | Access |
|---------|---------|--------|
| ... | ... | ... |

### Getting Started
- /help - List all commands
- /help /command-name - Details for specific command
```

**Roles to update**:
- [ ] 10-roles/02-product-owner.md - Add PM commands + examples
- [ ] 10-roles/04-architect.md - Add Architect commands + examples
- [ ] 10-roles/05-implementer.md - Add Implementer commands + examples
- [ ] 10-roles/06-reviewer.md - Add Reviewer commands + examples
- [ ] 10-roles/09-codeowner.md - Add CodeOwner commands + deployment controls
- [ ] 10-roles/07-devops.md - Add DevOps commands + release controls

### Phase 3: Template Updates (50-templates/)

- [ ] 50-templates/03-story.md - Add DoR reference + /ready guidance
- [ ] 50-templates/05-pull-request.md - Add evidence mapping + /review guidance
- [ ] 50-templates/06-dod-checklist.md - Add /done reference
- [ ] Create 50-templates/release-checklist.md - Add /deploy, /release guidance

### Phase 4: Workflow Documentation

- [ ] Update 90-guides/03-operating-manual.md - Add workflow diagrams with /commands
- [ ] Update 70-enforcement/*.yml - Add comments referencing /command triggers
- [ ] Create video guide showing /commands in action (future)

### Phase 5: Validation

- [ ] Test Issue workflow: Idea → /ready → /in-progress → /review → /done → /release
- [ ] Test PR workflow: Create PR → /review → /done → merge
- [ ] Test Release workflow: /status → /deploy → /release
- [ ] Test Role Access: Verify each role can only execute allowed commands
- [ ] Test Error Messages: Confirm /help text is clear when commands fail

---

## Quick Reference

### Command by Role

**Product Owner** (10 commands):
`/help`, `/status`, `/approve-idea`, `/ready`, `/in-progress`, `/assign`, `/label`, `/milestone`, `/estimate`, `/move`

**Architect** (5 commands):
`/help`, `/status`, `/approve-idea`, `/request-review`, `/cc`

**Implementer** (7 commands):
`/help`, `/status`, `/in-progress`, `/request-review`, `/cc`, `/commit`, `/label`

**Reviewer** (5 commands):
`/help`, `/status`, `/request-review`, `/review`, `/cc`

**CodeOwner** (15 commands):
All commands available

**DevOps** (5 commands):
`/help`, `/status`, `/release`, `/deploy`, `/move`

### Command by Workflow Step

**Issue Creation**:
- Template: 50-templates/03-story.md
- Next: `/ready` when DoR complete

**Issue Approval**:
- Command: `/approve-idea`
- Who: PM or Architect
- Then: `/ready` to move to Ready state

**Work Assignment**:
- Command: `/assign @user`
- Who: PM
- Labeled: `owner:user`

**Work Start**:
- Command: `/in-progress`
- Who: Assigned implementer
- Labeled: `status:in-progress`

**Code Review**:
- Command: `/review`
- Who: Reviewer
- Validates: All CI + evidence + DoD

**Merge & Close**:
- Command: `/done`
- Who: CodeOwner
- Actions: Merge PR, close issue, mark Done

**Release**:
- Commands: `/deploy` (DevOps) → `/release` (DevOps)
- Validates: All issues closed, all PRs merged
- Then: Issues marked Released, tag created

### Troubleshooting: Command Access

**Problem**: "Permission Denied: You do not have access"

**Solution**:
1. Check your role: Ask PM or CodeOwner
2. Request role access: Contact @nsin08 (CodeOwner)
3. See specific role guide (10-roles/0X-*.md)

**Problem**: "Command validation failed: Issue is not in 'Approved' state"

**Solution**:
1. Run `/status` to see current state
2. Follow state machine: Idea → Approved → Ready → In Progress → In Review → Done → Released
3. See 20-rules/01-state-machine.md for diagram

**Problem**: "Evidence mapping incomplete for criterion 2"

**Solution**:
1. Add commit referencing criterion 2
2. Update PR evidence mapping table
3. Run `/review` again to revalidate

---

## References

- **Roles**: 10-roles/
- **Rules**: 20-rules/ (especially 01-state-machine.md, 02-dor, 03-dod, 08-pr-hygiene.md)
- **Templates**: 50-templates/
- **Architecture**: 30-commands/10-command-taxonomy.md
- **RBAC Matrix**: 30-commands/11-role-matrix.md
- **/review Integration**: 30-commands/02-review-integration.md
