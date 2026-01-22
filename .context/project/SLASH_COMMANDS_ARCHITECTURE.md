# Slash Commands for GitHub Workflow Automation: A Technical Architecture

**Author**: Architect  
**Date**: January 22, 2026  
**Version**: 1.0  
**Status**: Design Phase  
**Related Issue**: [#30](https://github.com/nsin08/space_framework/issues/30)

---

## Executive Summary

Slash commands (`/command-name`) provide a discoverable, role-based interface for enforcing GitHub workflow governance within issue comments and PR discussions. Rather than requiring users to memorize GitHub Actions, label taxonomies, and workflow rules, slash commands abstract these details behind a simple, composable command vocabulary.

This paper defines the architectural foundation, design patterns, command taxonomy, and implementation strategy for the slash commands system within the space_framework.

---

## 1. Problem Statement

### Current State
Users currently interact with the space_framework through:
- **GitHub Labels**: `type:story`, `status:ready`, `epic:user-auth`, etc.
- **GitHub Milestones**: `v1.0`, `Phase 1`, etc.
- **GitHub Projects**: Boards with columns (Backlog, In Progress, Done)
- **Workflow Rules**: Implicit expectations (e.g., "add DoR checklist before moving to Ready")

### Gaps
1. **High Cognitive Load**: Users must remember 30+ labels, milestone naming, project column semantics
2. **Silent Failures**: Users apply labels incorrectly; violations detected only at CI time
3. **Scattered Actions**: Status updates require multiple manual steps (label + comment + board move)
4. **No Discovery**: New team members have no way to discover available workflow actions
5. **Inconsistency**: Different roles apply labels differently; no standardization

### Desired State
- **Single Interface**: Type `/` and see available commands
- **Role-Aware**: `/ready` works if user is PM; other roles see permission error with help
- **Fail-Fast**: `/ready` validates Definition of Ready before succeeding
- **Composable**: Chain commands (`/assign @reviewer /request-review`)
- **Auditable**: Every command execution logged with actor, parameters, result

---

## 2. Architectural Principles

### 2.1 Command-Driven Governance
Commands encode governance rules directly into the workflow interface.

```
Rule 02: Definition of Ready (text file) 
   ↓
Enforcement: Workflow validation (GitHub Actions)
   ↓
UX: /ready command (abstraction)
   ↓
User Experience: Type /ready, get instant validation
```

### 2.2 Role-Based Access Control (RBAC)
Every command has a set of authorized roles.

```
/approve
├─ CodeOwner: ✅ Can execute
├─ Reviewer: ❌ Permission denied
└─ Implementer: ❌ Permission denied
```

### 2.3 State Machine Enforcement
Commands must respect the state machine (Idea → Approved → Ready → In Progress → In Review → Done → Released).

```
Issue is in "Idea" state
User types: /ready
Command checks: "Is state machine transition valid?"
- Current: Idea
- Requested: Ready
- Valid transition: Idea → Approved → Ready? 
- Result: ❌ Must be Approved first. Try /approve-idea
```

### 2.4 Idempotency
Commands can be re-executed safely without side effects.

```
/assign @alice  (first time: alice assigned)
/assign @alice  (second time: already assigned, no change, same result)
```

### 2.5 Audit Trail
Every command execution creates an immutable record.

```
[2026-01-22 14:30] User: @sachshar | Command: /ready | Issue: #30 | Status: ✅ Success
[2026-01-22 14:31] User: @sachshar | Command: /move | Issue: #30 | Target: In Progress | Status: ✅ Success
```

---

## 3. System Architecture

### 3.1 Component Stack

```
┌─────────────────────────────────────────────────────────────┐
│  User Types: /ready (in issue comment)                      │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────┴──────────────────────────────────────┐
│  GitHub Issue Comment Event (webhook)                       │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────┴──────────────────────────────────────┐
│  70-enforcement/18-command-parser.yml                       │
│  (trigger: on issue_comment)                                │
│  - Parse comment for /command syntax                        │
│  - Extract command name + parameters                        │
│  - Route to appropriate handler                             │
└──────────────────────┬──────────────────────────────────────┘
                       │
        ┌──────────────┼──────────────┐
        │              │              │
    ┌───▼───┐      ┌──▼──┐       ┌───▼──┐
    │/help  │      │/ready│      │/done │
    │handler│      │handler│      │handler│
    │       │      │       │      │      │
    │70-e.. │      │70-e.. │      │70-e.. │
    └───┬───┘      └──┬────┘      └───┬──┘
        │             │               │
        └─────────────┼───────────────┘
                      │
        ┌─────────────▼──────────────┐
        │ Shared Context Layer       │
        ├────────────────────────────┤
        │- Load issue state          │
        │- Validate user role        │
        │- Check state machine       │
        │- Validate Definition of... │
        │- Update GitHub objects     │
        │- Write audit log           │
        └────────────────────────────┘
```

### 3.2 File Organization (Rule 11)

```
space_framework/
├── 10-roles/                    (Existing)
│   └── 0X-role-guide.md         (Add /command examples per role)
│
├── 20-rules/                    (Existing)
│   └── 0X-slash-commands.md     (NEW: Command taxonomy + rules)
│
├── 30-commands/                 (NEW: Command specification & schema)
│   ├── 00-index.md
│   ├── 01-registry.yml          (Command → handler mapping)
│   ├── 02-command-schema.yml    (YAML schema for command definition)
│   ├── 03-role-matrix.yml       (Role → command permissions)
│   ├── 04-error-patterns.yml    (Standardized error messages)
│   └── commands/
│       ├── help.md
│       ├── ready.md
│       ├── done.md
│       ├── assign.md
│       ├── label.md
│       ├── move.md
│       ├── estimate.md
│       ├── review.md
│       └── commit.md
│
├── 70-enforcement/              (Existing)
│   ├── 18-command-parser.yml    (NEW: Main entry point)
│   └── 18-*-handler.yml         (NEW: Handler workflows)
│
└── 90-guides/
    └── 0X-slash-commands.md     (NEW: User guide)
```

---

## 4. Command Taxonomy

### 4.1 Core Command Categories

#### Workflow State Commands
Move issues through the state machine.

| Command | Current State | Target State | Authorized Roles |
|---------|--------------|--------------|------------------|
| `/approve-idea` | Idea | Approved | PM, Architect, CodeOwner |
| `/ready` | Approved | Ready | PM |
| `/in-progress` | Ready | In Progress | Implementer, PM |
| `/request-review` | In Progress | In Review | Implementer |
| `/done` | In Review | Done | CodeOwner, Reviewer |
| `/release` | Done | Released | DevOps, CodeOwner |

#### Meta Commands
Provide information and system control.

| Command | Purpose | Example |
|---------|---------|---------|
| `/help` | List all commands | `/help` or `/help /ready` |
| `/status` | Show issue state + metadata | `/status` |
| `/history` | Show command history on this issue | `/history` |
| `/audit` | Show user's command execution history | `/audit @me --limit 10` |

#### Assignment Commands
Assign and route work.

| Command | Purpose | Authorized Roles |
|---------|---------|------------------|
| `/assign @user` | Assign issue owner | PM, Architect, CodeOwner |
| `/request-review @user` | Request PR/issue review | Implementer, Author |
| `/cc @user` | Add user to discussion | Any |

#### Classification Commands
Label and categorize work.

| Command | Purpose | Example |
|---------|---------|---------|
| `/label label1 label2` | Apply labels | `/label type:story status:urgent` |
| `/unlabel label1` | Remove labels | `/unlabel status:blocked` |
| `/milestone name` | Add to milestone | `/milestone v1.0` |
| `/estimate points` | Set story points | `/estimate 8` |

#### Management Commands
Control issue/PR lifecycle.

| Command | Purpose | Authorized Roles |
|---------|---------|------------------|
| `/move column` | Move on project board | PM, CodeOwner |
| `/close reason` | Close with reason | Author, PM, CodeOwner |
| `/reopen` | Reopen closed issue | Author, PM |
| `/lock` | Lock discussion | CodeOwner, Moderator |

#### Integration Commands
Trigger external actions.

| Command | Purpose | Authorized Roles |
|---------|---------|------------------|
| `/commit` | Validate commit message | Implementer |
| `/review` | Request automated review | Implementer, Author |
| `/deploy` | Trigger deployment | DevOps, CodeOwner |

---

## 5. Command Specification Format

Each command is defined in a standard YAML structure:

```yaml
# 30-commands/commands/ready.md
---
name: "ready"
display: "/ready"
description: "Move issue from Approved → Ready state"
aliases: ["r"]
category: "Workflow State"
authorized_roles:
  - PM
  - Architect (if self-assigned)
parameters: []
prerequisites:
  - state: "Approved"
    action: "Issue must be in Approved state"
  - dor_checklist: "All Definition of Ready items must be checked"
checks:
  - name: "State validation"
    rule: "current_state == 'Approved'"
    error: "Cannot move to Ready from {{ current_state }}. Current path: {{ state_transition_path }}"
  - name: "DoR validation"
    rule: "dor_checklist.all_complete"
    error: "Definition of Ready incomplete. Complete these items:\n{{ dor_incomplete_items }}"
effects:
  - type: "label"
    action: "add"
    value: "status:ready"
  - type: "label"
    action: "remove"
    value: "status:approved"
  - type: "comment"
    value: "Issue moved to **Ready** state ✅\n- DoR validated\n- Ready for implementation"
  - type: "audit"
    value: "Issue transitioned: Approved → Ready"
---

## How It Works

1. **Parse**: User types `/ready`
2. **Validate Role**: Check if user is PM or self-assigned Architect
3. **Validate State**: Confirm issue is in "Approved" state
4. **Validate Prerequisites**: 
   - Check all Definition of Ready items are complete
5. **Apply Effects**:
   - Add `status:ready` label
   - Remove `status:approved` label
   - Post confirmation comment
   - Log to audit trail
6. **Respond**: Post result comment (success or error details)
```

---

## 6. Role-Based Access Control (RBAC)

### 6.1 Role-to-Command Mapping

```yaml
# 30-commands/03-role-matrix.yml
---
roles:
  PM:
    commands:
      - /help
      - /status
      - /approve-idea
      - /ready
      - /in-progress
      - /assign
      - /label
      - /milestone
      - /estimate
      - /move
      - /close
  
  Architect:
    commands:
      - /help
      - /status
      - /approve-idea
      - /request-review
      - /cc
  
  Implementer:
    commands:
      - /help
      - /status
      - /in-progress
      - /request-review
      - /cc
      - /commit
      - /label (self-only)
  
  Reviewer:
    commands:
      - /help
      - /status
      - /request-review (if assigned)
      - /cc
      - /review
  
  CodeOwner:
    commands:
      - /help
      - /status
      - /done
      - /release
      - /move
      - /lock
      - /deploy (CRITICAL: only this role)
      - (all other commands)
```

### 6.2 Role Resolution

Commands determine user's role via:

1. **GitHub Teams** (primary): Check if user is member of `@org/role-pm`, `@org/role-implementer`, etc.
2. **CODEOWNERS** (fallback): Parse `.github/CODEOWNERS` for patterns
3. **Issue Assignment** (secondary): If user is assignee, grant Implementer permissions
4. **PR Author** (secondary): If user authored the PR, grant certain permissions

```python
# Pseudocode
def get_user_role(user, issue):
    # Check GitHub Teams first
    for role in ROLES:
        if user in github.teams[f"org/role-{role}"]:
            return role
    
    # Fallback: parse CODEOWNERS
    if user in CODEOWNERS[issue.file]:
        return "CodeOwner"
    
    # Check assignment
    if issue.assignee == user:
        return "Implementer"
    
    # Default
    return "Contributor"
```

---

## 7. Error Handling & User Experience

### 7.1 Error Response Pattern

Every command failure is informative:

```
❌ Command Failed: /ready

**Reason**: Issue is not in "Approved" state

**Current Path**: Idea → Approved → Ready
**You Are Here**: Idea
**Next Action**: Move issue to Approved state first

**Try These**:
1. /approve-idea  (if you are PM/Architect)
2. Ask @sachshar (PM) to approve this issue

**Need Help?**: /help /ready
```

### 7.2 Permission Denied Pattern

```
❌ Permission Denied: /approve-idea

**Reason**: You do not have permission to execute this command

**Your Role**: Implementer
**Required Roles**: PM, Architect, CodeOwner

**Next Steps**:
1. Ask @sachshar (@PM) to approve this issue
2. Request access to PM role
3. Contact @nsin08 (CodeOwner) for role assignment

**Learn More**: /help /approve-idea
```

### 7.3 Success Response

```
✅ Command Executed: /ready

**Action**: Moved issue to Ready state

**Changes**:
- Label added: `status:ready`
- Label removed: `status:approved`
- Ready for implementation
- Story points: 8

**Next Steps**:
- PM assigns to Implementer: /assign @implementer
- Start work: /in-progress

**Audit**: [View execution details](#)
```

---

## 8. Implementation Strategy

### Phase 1: Foundation (13 points)
- [ ] Create 30-commands/ directory structure
- [ ] Define command specification schema
- [ ] Implement command parser workflow (18-command-parser.yml)
- [ ] Implement 5 core commands: `/help`, `/ready`, `/done`, `/assign`, `/label`
- [ ] Define role-based access control (role-matrix.yml)
- [ ] Set up audit logging to .context/project/audit.log
- [ ] Create unit tests for command parsing and RBAC

**Definition of Ready**:
- [ ] Command taxonomy finalized (this document)
- [ ] Role matrix approved by CodeOwner
- [ ] Error message patterns standardized
- [ ] Test issue created for manual validation

### Phase 2: Extended Commands (8 points)
- [ ] Implement advanced commands: `/commit`, `/review`, `/move`, `/estimate`
- [ ] Add GitHub Copilot integration for auto-review
- [ ] Implement `/history` and `/audit` meta-commands
- [ ] Add command suggestions in comment autocomplete

### Phase 3: Polish & Scale (future)
- [ ] Performance optimization (cache role lookups)
- [ ] Analytics dashboard (command usage patterns)
- [ ] Custom command definitions per repo
- [ ] Integration with Slack/email notifications

---

## 9. Risks & Mitigations

| Risk | Severity | Impact | Mitigation |
|------|----------|--------|-----------|
| **Command proliferation** | Medium | User confusion, maintenance burden | Strict curation; v1 = 5 commands only |
| **Role lookup failures** | Medium | Command execution blocked | Cache roles; fallback to CODEOWNERS parsing |
| **GitHub API rate limits** | Low | Workflow timeouts on busy repos | Batch operations; queue commands |
| **Workflow permissions** | High | 403 errors (already fixed) | Validate permissions in initial deployment |
| **Silent failures** | High | User thinks command worked but didn't | Always post result comment; log errors |
| **Typos block execution** | Low | `/read` instead of `/ready` doesn't work | Suggest correct syntax in error; list available commands |
| **Security: Command injection** | High | User could inject GitHub Actions syntax | Strict parameter validation; no bash/shell interpolation |
| **Security: RBAC bypass** | High | Non-PM runs `/release` on prod | Validate role on every command; audit trail |

---

## 10. Security Considerations

### 10.1 Input Validation
All command parameters are validated:

```
INVALID: /label "rm -rf /"  (shell injection attempt)
VALID:   /label type:story  (safe label name)
```

### 10.2 Rate Limiting
Prevent command spam:

```
Max 10 commands per issue per minute
Max 100 commands per user per hour
```

### 10.3 Audit Immutability
Audit log is append-only; never deleted or modified:

```yaml
# .context/project/audit.log
2026-01-22T14:30:45Z | actor: @sachshar | command: /ready | issue: #30 | result: SUCCESS | details: "Issue transitioned: Approved → Ready"
```

### 10.4 Role Validation on Every Command
User role is re-validated on every execution (not cached):

```
/ready executed by @sachshar
Check: Is @sachshar still in PM team? (GitHub Teams API call)
Result: Yes → Execute | No → Permission Denied
```

---

## 11. Success Metrics

### 11.1 Adoption Metrics
- Number of slash commands executed per week
- Percentage of issues using slash commands (target: 80% by month 2)
- Command execution success rate (target: > 95%)

### 11.2 Quality Metrics
- Reduction in manual label application errors
- Reduction in workflow violations (pre-command vs post-command)
- Time to move issue through state machine (target: < 2 min)

### 11.3 User Satisfaction
- User survey: "Commands are discoverable" (target: > 8/10)
- User survey: "Commands reduce cognitive load" (target: > 8/10)

---

## 12. Future Enhancements

### 12.1 AI-Powered Suggestions
```
Issue opened → /help-suggest
"Based on this issue title/description, consider: /label epic:authentication /estimate 5"
```

### 12.2 Composite Commands
```
/ready-and-assign @alice
(Shorthand for /ready && /assign @alice && /in-progress)
```

### 12.3 Scheduled Commands
```
/schedule "/release" 2026-02-01T09:00:00Z
(Scheduled release to specific time)
```

### 12.4 Command Hooks
```
/on-done run "npm test" && post-release-notes
(Chainable post-command actions)
```

---

## 13. Related Governance Framework

This feature integrates with existing space_framework rules:

- **Rule 01**: State Machine (commands enforce transitions)
- **Rule 02**: Definition of Ready (commands validate DoR)
- **Rule 03**: Definition of Done (commands validate DoD)
- **Rule 05**: Approval Gates (commands enforce gates)
- **Rule 11**: File Organization (/command specs in 30-commands/)
- **Rule 12**: Label Taxonomy (commands apply labels consistently)

---

## 13a. Role, Workflow & Template Integration

### 13a.1 Role Guide Integration (10-roles/)

Each role guide (PM, Product Owner, Architect, Implementer, Reviewer, CodeOwner, DevOps) includes a "Slash Commands" section:

**Example: 10-roles/03-product-owner.md**
```markdown
## Slash Commands Quick Reference

As a Product Owner, you have access to these commands:

| Command | Purpose | When to Use |
|---------|---------|------------|
| `/help` | List all available commands | Anytime |
| `/status` | Check issue state & metadata | Before /ready or /approve-idea |
| `/approve-idea` | Move issue: Idea → Approved | After DoR validation |
| `/ready` | Move issue: Approved → Ready | When ready for implementation |
| `/in-progress` | Move issue: Ready → In Progress | When work starts |
| `/assign @user` | Assign issue owner | Distribute work |
| `/label label` | Apply labels for categorization | Organize backlog |
| `/milestone name` | Add to release milestone | Plan release scope |
| `/estimate points` | Set story points | Capacity planning |
| `/move column` | Move on project board | Track progress |

### Getting Help
- `/help` - List all commands
- `/help /ready` - Detailed help for specific command
```

**Implemented across all 6 roles**:
- PM: Full command access (planning, estimation, approval, state transitions)
- Architect: Approval & review commands
- Implementer: Work state + review commands
- Reviewer: Review validation + meta commands
- CodeOwner: All commands + release control
- DevOps: Deployment commands

### 13a.2 Workflow Integration

Slash commands are embedded at key workflow steps:

#### Issue Workflow
```
Idea Created
   ↓ [Template: 50-templates/03-story.md guides user]
   ↓ User sees: "Next: Complete Definition of Ready checklist"
   ↓ [User completes DoR in issue description]
   ↓ [User runs: /ready]
   ↓ [Workflow validates DoR, moves label: Approved → Ready]
   ↓ [System assigns to Implementer: /assign @impl]
   ↓ Implementer starts work
   ↓ [Implementer runs: /in-progress]
   ↓ Ready to implement
```

#### Pull Request Workflow
```
PR Created
   ↓ [Template: 50-templates/05-pull-request.md guides user]
   ↓ User sees: "Next: Run /review before merge"
   ↓ [Reviewer assigned automatically]
   ↓ [Reviewer runs: /review]
   ↓ [Workflow validates:
   ├─ All required approvals
   ├─ CI/CD passing
   ├─ Definition of Done met
   ├─ Evidence mapped (Rule 04)
   └─ Auto-assigns for merge review]
   ↓ CodeOwner merges: /done
   ↓ PR closed + issue closed
```

#### Release Workflow
```
Issues in Done state
   ↓ DevOps runs: /release
   ↓ [Workflow validates:
   ├─ All issues closed
   ├─ All PRs merged
   ├─ Changelog generated
   └─ Release notes ready]
   ↓ Tag created + release published
   ↓ Issue: #30 moved to Released state
```

### 13a.3 Template Integration

#### Story Template (50-templates/03-story.md)
```markdown
---
name: Story
about: A user-facing feature or capability
---

## User Story

As a [role], I want [action], so that [benefit]

## Acceptance Criteria

- [ ] Criterion 1
- [ ] Criterion 2

## Definition of Ready

- [ ] Story is sized and estimated
- [ ] Dependencies identified
- [ ] Design reviewed by Architect
- [ ] **Next**: Run `/ready` when all items complete

## Definition of Done

- [ ] Code written and tested
- [ ] PR passes review: `/review`
- [ ] **Next**: Run `/done` when ready to close
```

#### Pull Request Template (50-templates/05-pull-request.md)
```markdown
## Description

Closes #[issue number]

## Changes

- Change 1
- Change 2

## Evidence Mapping (Rule 04)

- [x] Acceptance criterion 1: [commit hash]
- [x] Acceptance criterion 2: [commit hash]

## Testing

- [ ] Unit tests pass
- [ ] Integration tests pass

## Definition of Done Validation

**Before merge**, run:
```
/review
```

This validates:
- [ ] All CI checks passing
- [ ] Code review completed
- [ ] Definition of Done met
- [ ] Evidence properly mapped

**After validation**, CodeOwner:
```
/done
```
```

**Both templates explicitly reference `/commands`** with inline help links.

### 13a.4 Integration Summary

| Framework Element | /Commands Integration | Implementation |
|-------------------|----------------------|-----------------|
| **10-roles/** (6 files) | Each role has /command quick ref + help section | Per-role command matrix |
| **20-rules/** (12 files) | Rule enforcement via /command validation | /ready validates DoR, /review validates DoD |
| **50-templates/** (7 files) | Templates reference /commands at key steps | "Next: Run /ready", "Before merge: /review" |
| **70-enforcement/** (17 files) | Commands parsed + executed by workflows | 18-command-parser.yml + handlers |
| **90-guides/** (3 files) | Beginner guide includes /commands | User guide + quick start |

**Total Impact**: All 6 roles + 4 workflows + 2 main templates now include /commands.

---

## 14. Conclusion

Slash commands provide a **discoverable, auditable, role-based interface** for enforcing GitHub workflow governance. By encoding rules directly into the UX, they reduce cognitive load, prevent violations, and create a self-documenting governance system.

The phased approach (MVP + extended + polish) de-risks delivery while validating the concept early.

---

## Appendix A: Example Workflows

### Workflow 1: PM Approves Issue
```
Issue #30 created (state: Idea)
PM reads issue: "Looks good"
PM types: /approve-idea
✅ Issue moved to "Approved" (label: status:approved)
```

### Workflow 2: Implementer Starts Work
```
Issue #30 ready (state: Ready, assigned to @alice)
Alice reads issue
Alice types: /in-progress
✅ Issue moved to "In Progress" (label: status:in-progress)
```

### Workflow 3: Request Review
```
PR #100 created (author: @alice)
Alice finishes code
Alice types: /request-review
✅ PR marked for review (label: status:in-review)
✅ Reviewer @bob assigned automatically (based on CODEOWNERS)
```

### Workflow 4: CodeOwner Approves & Releases
```
PR #100 approved (state: In Review)
CodeOwner reads approval
CodeOwner types: /done
✅ Issue moved to "Done" (label: status:done)
CodeOwner types: /release
✅ Issue moved to "Released" (label: status:released)
✅ Deployment triggered (DevOps workflow)
```

---

**End of Document**

---

*This document is a living specification. Updates should be tracked in version control and announced to #space-framework-devs.*
