# Slash Commands: Complete Taxonomy & Specifications

**Version**: 1.0  
**Last Updated**: January 22, 2026  
**Related**: [Architecture Paper](./../.context/project/SLASH_COMMANDS_ARCHITECTURE.md)

---

## Overview

This document provides the complete command taxonomy, including all commands, their parameters, effects, and authorized users.

---

## 1. Workflow State Machine Commands

These commands move issues through the space_framework state machine:

```
Idea → Approved → Ready → In Progress → In Review → Done → Released
```

### 1.1 `/approve-idea`

**Description**: Move issue from Idea → Approved state

**Syntax**: 
```
/approve-idea [reason]
```

**Parameters**:
- `reason` (optional): Why this idea is approved (e.g., "aligns with Q1 roadmap")

**Authorized Roles**:
- PM ✅
- Architect ✅
- CodeOwner ✅

**Prerequisites**:
- Issue must be in "Idea" state
- Issue must have description (not empty)

**Validation**:
- Check issue state == "Idea"
- Check issue description exists and is > 50 characters

**Effects**:
- Add label: `status:approved`
- Remove label: `status:idea` (if present)
- Add comment: `✅ Idea approved by @{actor}`
- Log to audit: `COMMAND_EXECUTED | /approve-idea | {issue} | {actor}`

**Error Cases**:
- ❌ "Issue is not in Idea state. Current: {state}"
- ❌ "Issue description is empty. Please add context before approving."

**Example**:
```
User: /approve-idea Aligns with Q1 roadmap
Result: ✅ Issue moved to Approved
```

---

### 1.2 `/ready`

**Description**: Move issue from Approved → Ready state

**Syntax**: 
```
/ready
```

**Parameters**: None

**Authorized Roles**:
- PM ✅
- Architect (self-assigned only) ⚠️

**Prerequisites**:
- Issue must be in "Approved" state
- All Definition of Ready items must be checked

**Validation**:
- Check issue state == "Approved"
- Check DoR checklist: all items completed
- Check epic link (must be linked to an epic if subtask)

**Effects**:
- Add label: `status:ready`
- Remove label: `status:approved`
- Add comment: `✅ Issue is Ready for implementation`
- Update project board: move to "Ready" column

**Error Cases**:
- ❌ "Issue is not in Approved state. Current: {state}"
- ❌ "Definition of Ready incomplete:\n- [ ] Item 1\n- [ ] Item 2"
- ❌ "Issue must be linked to an Epic. Use /link-epic #epic-number"

**Example**:
```
User: /ready
Result: ✅ Issue moved to Ready
Changes: status:approved removed, status:ready added
```

---

### 1.3 `/in-progress`

**Description**: Move issue from Ready → In Progress state

**Syntax**: 
```
/in-progress
```

**Parameters**: None

**Authorized Roles**:
- Implementer (if assigned) ✅
- PM ✅
- CodeOwner ✅

**Prerequisites**:
- Issue must be in "Ready" state
- Issue must be assigned to someone

**Validation**:
- Check issue state == "Ready"
- Check issue assignee is not empty

**Effects**:
- Add label: `status:in-progress`
- Remove label: `status:ready`
- Create a branch if not exists: `{assignee}/issue-{issue-number}`
- Add comment: `🚀 @{assignee} started working on this`

**Error Cases**:
- ❌ "Issue is not in Ready state. Current: {state}"
- ❌ "Issue must be assigned. Use /assign @user"

**Example**:
```
User: @alice /in-progress
Result: ✅ Issue moved to In Progress
Branch created: alice/issue-30
```

---

### 1.4 `/request-review`

**Description**: Move issue from In Progress → In Review state

**Syntax**: 
```
/request-review [@reviewer1] [@reviewer2]
```

**Parameters**:
- `@reviewer` (optional): Mention specific reviewers; if not provided, use CODEOWNERS

**Authorized Roles**:
- Implementer (if assigned) ✅
- Author (if PR author) ✅
- PM ✅

**Prerequisites**:
- Issue must be in "In Progress" state
- PR must exist (or issue must be linked to a PR)

**Validation**:
- Check issue state == "In Progress"
- Check PR exists and is not draft
- Check reviewers are valid GitHub users

**Effects**:
- Add label: `status:in-review`
- Remove label: `status:in-progress`
- Request review from specified users (or CODEOWNERS)
- Add comment: `👀 Requested review from @reviewer1 @reviewer2`

**Error Cases**:
- ❌ "Issue is not in In Progress state. Current: {state}"
- ❌ "No PR found for this issue. Link PR with /link-pr #pr-number"
- ❌ "User @invalid does not exist"

**Example**:
```
User: /request-review @bob @charlie
Result: ✅ Review requested from @bob and @charlie
```

---

### 1.5 `/done`

**Description**: Move issue from In Review → Done state

**Syntax**: 
```
/done
```

**Parameters**: None

**Authorized Roles**:
- CodeOwner ✅
- Reviewer (if approved PR) ⚠️

**Prerequisites**:
- Issue must be in "In Review" state
- PR must be approved (all required reviews collected)
- Definition of Done checklist must be complete

**Validation**:
- Check issue state == "In Review"
- Check DoD checklist: all items completed
- Check PR status: approved and ready to merge

**Effects**:
- Add label: `status:done`
- Remove label: `status:in-review`
- Merge PR (if exists)
- Add comment: `✅ Issue completed and merged`

**Error Cases**:
- ❌ "Issue is not in In Review state. Current: {state}"
- ❌ "Definition of Done incomplete"
- ❌ "PR not approved. Pending reviews: @bob"

**Example**:
```
User: /done
Result: ✅ Issue moved to Done, PR merged
```

---

### 1.6 `/release`

**Description**: Move issue from Done → Released state

**Syntax**: 
```
/release [version]
```

**Parameters**:
- `version` (optional): Release version (e.g., v1.0.0); defaults to next semver

**Authorized Roles**:
- CodeOwner ✅
- DevOps ✅

**Prerequisites**:
- Issue must be in "Done" state
- Must be in a releasable milestone or have `type:feature` label

**Validation**:
- Check issue state == "Done"
- Check version format (semver or release branch name)

**Effects**:
- Add label: `status:released`
- Remove label: `status:done`
- Tag commit with version
- Trigger release workflow
- Add comment: `🎉 Released in {version}`

**Error Cases**:
- ❌ "Issue is not in Done state. Current: {state}"
- ❌ "Invalid version format. Expected semver (v1.0.0)"

**Example**:
```
User: /release v1.0.0
Result: ✅ Issue released, tag created v1.0.0
```

---

## 2. Assignment & Routing Commands

### 2.1 `/assign @user`

**Description**: Assign issue owner

**Syntax**:
```
/assign @user1 [@user2] ...
```

**Parameters**:
- `@user` (required): GitHub username to assign

**Authorized Roles**:
- PM ✅
- Architect ✅
- CodeOwner ✅
- Issue Author (self-assign only) ⚠️

**Effects**:
- Assign issue to user
- Add comment: `Assigned to @user`
- Log audit: `ASSIGNED | @user | by @actor`

**Error Cases**:
- ❌ "User @invalid does not exist"
- ❌ "Permission denied: Only PM can assign to others"

**Example**:
```
User: /assign @alice @bob
Result: ✅ Assigned to @alice and @bob
```

---

### 2.2 `/request-review @user`

**Description**: Request review from specific user

**Syntax**:
```
/request-review @user1 [@user2] ...
```

**Parameters**:
- `@user` (required): GitHub username to request review from

**Authorized Roles**:
- Implementer ✅
- PR Author ✅

**Effects**:
- Request GitHub PR review from user
- Add comment: `👀 Requested review from @user`

**Error Cases**:
- ❌ "User @invalid does not exist"
- ❌ "No PR found. Create a PR first"

---

### 2.3 `/cc @user`

**Description**: Add user to discussion (mention for awareness)

**Syntax**:
```
/cc @user1 [@user2] ...
```

**Parameters**:
- `@user` (required): GitHub username to notify

**Authorized Roles**: All (Any user)

**Effects**:
- Add comment: `cc: @user1 @user2 (for awareness)`
- Users receive notification

---

## 3. Classification & Metadata Commands

### 3.1 `/label label1 [label2] ...`

**Description**: Apply labels to issue

**Syntax**:
```
/label type:story status:ready epic:auth
```

**Parameters**:
- `label` (required): Label name (must match label taxonomy)

**Authorized Roles**:
- PM ✅
- Architect ✅
- CodeOwner ✅
- Implementer (self-assigned issues only) ⚠️

**Validation**:
- Check label exists in label taxonomy
- Check label format: `category:value` or `category-value`

**Effects**:
- Add labels to issue
- Log audit: `LABELED | {labels} | by @actor`

**Error Cases**:
- ❌ "Label type:invalid does not exist. Valid types: story, task, epic, bug"
- ❌ "Cannot apply label: {label}. You only have permission on assigned issues"

**Example**:
```
User: /label type:story status:urgent epic:user-auth
Result: ✅ Labels applied: type:story, status:urgent, epic:user-auth
```

---

### 3.2 `/unlabel label1 [label2] ...`

**Description**: Remove labels from issue

**Syntax**:
```
/unlabel status:ready status:blocked
```

**Parameters**:
- `label` (required): Label name to remove

**Authorized Roles**: Same as `/label`

**Effects**:
- Remove labels from issue
- Log audit: `UNLABELED | {labels} | by @actor`

---

### 3.3 `/estimate points`

**Description**: Set story point estimate

**Syntax**:
```
/estimate 8
/estimate 5 3 (high-low-medium estimate)
```

**Parameters**:
- `points` (required): Story points (1-40, Fibonacci: 1, 2, 3, 5, 8, 13, 21, 40)

**Authorized Roles**:
- PM ✅
- Architect ✅

**Validation**:
- Check points is valid Fibonacci number
- Check issue type allows estimation (stories/tasks, not epics)

**Effects**:
- Add label: `estimate:{points}`
- Remove old estimate label if exists
- Add comment: `📊 Estimated at {points} points`

**Error Cases**:
- ❌ "Invalid estimate: 15. Use Fibonacci: 1, 2, 3, 5, 8, 13, 21, 40"
- ❌ "Cannot estimate: Epics use story sum, not direct estimates"

**Example**:
```
User: /estimate 8
Result: ✅ Estimated at 8 points
```

---

### 3.4 `/milestone version`

**Description**: Add issue to milestone

**Syntax**:
```
/milestone v1.0.0
/milestone Phase-1
```

**Parameters**:
- `version` (required): Milestone name

**Authorized Roles**:
- PM ✅
- CodeOwner ✅

**Validation**:
- Check milestone exists

**Effects**:
- Assign issue to milestone
- Log audit: `MILESTONE_SET | {milestone} | by @actor`

---

## 4. Meta & Information Commands

### 4.1 `/help [command]`

**Description**: Show available commands or help for specific command

**Syntax**:
```
/help                    (show all commands)
/help /ready             (show help for /ready)
/help state-machine      (show all state-machine commands)
```

**Parameters**:
- `command` (optional): Specific command name

**Authorized Roles**: All

**Effects**:
- Post help text as comment
- Include syntax, authorized roles, examples

**Example**:
```
User: /help /ready
Result: Shows detailed help for /ready command
```

---

### 4.2 `/status`

**Description**: Show current issue state and metadata

**Syntax**:
```
/status
```

**Parameters**: None

**Authorized Roles**: All

**Effects**:
- Post status comment with:
  - Current state
  - Assignee
  - Labels
  - Estimate
  - Milestone
  - Related PR
  - Last updated

**Example**:
```
User: /status
Result:
📊 Issue Status
State: In Progress
Assignee: @alice
Estimate: 8 points
Labels: type:story, epic:auth, status:in-progress
Milestone: v1.0.0
PR: #100
Last Updated: 5 minutes ago
```

---

### 4.3 `/history [limit]`

**Description**: Show command history for this issue

**Syntax**:
```
/history              (last 10 commands)
/history 20           (last 20 commands)
```

**Parameters**:
- `limit` (optional): Number of commands to show (default: 10)

**Authorized Roles**: All

**Effects**:
- Post command history as comment with timestamps and actors

---

### 4.4 `/audit @user [--limit N]`

**Description**: Show command execution history for a user

**Syntax**:
```
/audit @me             (my command history)
/audit @alice          (alice's command history)
/audit @alice --limit 20
```

**Parameters**:
- `@user` (required): User to audit
- `--limit` (optional): Number of entries to show (default: 10)

**Authorized Roles**:
- CodeOwner ✅
- PM (own history only) ⚠️
- Any user (own history only) ⚠️

**Effects**:
- Post audit log entries as comment with timestamps, commands, results

---

## 5. Management Commands

### 5.1 `/move column-name`

**Description**: Move issue on project board

**Syntax**:
```
/move Backlog
/move "In Progress"
/move Done
```

**Parameters**:
- `column` (required): Project board column name

**Authorized Roles**:
- PM ✅
- CodeOwner ✅

**Validation**:
- Check column exists on project board
- Check transition is valid (some columns may have restrictions)

**Effects**:
- Move issue to specified column on board
- Add comment: `📋 Moved to {column}`

**Error Cases**:
- ❌ "Column 'Invalid' does not exist"
- ❌ "Cannot move from Backlog to Done directly"

---

### 5.2 `/close [reason]`

**Description**: Close issue

**Syntax**:
```
/close
/close "Duplicate of #50"
/close "Not planned"
```

**Parameters**:
- `reason` (optional): Why issue is closed

**Authorized Roles**:
- Author ✅
- PM ✅
- CodeOwner ✅

**Effects**:
- Close issue
- Add comment: `🔒 Closed: {reason}`
- Remove from project board (optional)

---

### 5.3 `/reopen [reason]`

**Description**: Reopen closed issue

**Syntax**:
```
/reopen
/reopen "Found regression"
```

**Parameters**:
- `reason` (optional): Why reopening

**Authorized Roles**:
- Author ✅
- PM ✅
- CodeOwner ✅

**Effects**:
- Reopen issue
- Add comment: `🔓 Reopened: {reason}`

---

### 5.4 `/lock [reason]`

**Description**: Lock issue discussion

**Syntax**:
```
/lock
/lock "Off-topic discussion"
```

**Parameters**:
- `reason` (optional): Why locking

**Authorized Roles**:
- CodeOwner ✅
- Moderator ✅

**Effects**:
- Lock issue (no further comments)
- Add notification

---

## 6. Integration Commands (Phase 2+)

### 6.1 `/commit`

**Description**: Validate commit message format

**Syntax**:
```
/commit "fix: resolve null pointer exception"
```

**Parameters**:
- `message` (required): Commit message to validate

**Authorized Roles**:
- Implementer ✅
- Any (for local validation) ⚠️

**Validation**:
- Check message format matches conventional commits

**Effects**:
- Validate and provide feedback
- Add comment: `✅ Commit message valid`

---

### 6.2 `/review`

**Description**: Request automated code review against Definition of Done + Evidence Mapping

**Syntax**:
```
/review                           (request review - auto type)
/review --type code               (focus: code quality)
/review --type dod                (focus: DoD compliance)
/review --type security           (focus: security)
/review --type architecture       (focus: design)
/review --copilot                 (request Copilot review, Phase 3+)
```

**Parameters**:
- `--type` (optional): Review focus type
  - `code` (default): Code quality, maintainability, bugs
  - `dod`: Definition of Done compliance + evidence mapping
  - `security`: Vulnerabilities, secrets, input validation
  - `architecture`: Design patterns, system design
  - `all`: All checks

- `--copilot` (optional): Request GitHub Copilot automated review (Phase 3+)

**Authorized Roles**:
- Implementer (on own PR) ✅
- Author (on own PR) ✅
- Reviewer (on assigned PR) ✅
- PM ✅
- CodeOwner ✅

**Prerequisites**:
- Issue must be in "In Progress" state
- PR must exist and be linked to issue (`Closes #issue`)
- PR template must be complete
- CI must be passing (or show warning if some tests failing)

**Validation**:
1. PR Hygiene (Rule 08):
   - Linked to story (`Closes #<issue>`)
   - Template complete (no TODOs)
   - Single concern (one story, not multiple)
   - Reasonable size (< 10 files, < 300 lines added)
   - Up-to-date with main

2. Evidence Mapping (Rule 08 + DoD):
   - Each acceptance criterion mapped to test
   - Test locations specified (file path + line)
   - Status column filled (✅ or ❌)

3. CI Status:
   - Tests passing
   - No critical failures

4. Code Quality (automated):
   - No hardcoded secrets
   - No obvious vulnerabilities
   - Code readability checks

**Effects**:
- Post Review Checklist comment with validation results
- Auto-assign Reviewer from CODEOWNERS
- Tag reviewer in comment
- Log audit trail
- Move to "In Review" on project board (if configured)
- Add label: `status:in-review`

**Error Cases**:
- ❌ "PR not linked to story. Add: `Closes #42` to PR description"
- ❌ "PR template incomplete. Fill all sections before review"
- ❌ "Evidence mapping missing test locations for criterion 1-3"
- ❌ "Tests failing. Fix before requesting review"
- ❌ "PR too large (25 files, 450 lines). Split into smaller PRs"

**Example**:
```
User: /review
Result: ✅ PR Review Complete
- PR Hygiene: ✅ Valid
- Evidence Mapping: ✅ Complete
- Tests: ✅ Passing
- Reviewer: @bob assigned (from CODEOWNERS)
Ready for human review
```

**Related**:
- [Review Integration Guide](02-review-integration.md)
- [Reviewer Role](../10-roles/06-reviewer.md)
- [Rule 08: PR Hygiene](../20-rules/08-pr-hygiene.md)
- [Rule 03: Definition of Done](../20-rules/03-definition-of-done.md)

---

### 6.3 `/deploy`

**Description**: Trigger deployment

**Syntax**:
```
/deploy staging
/deploy production
```

**Parameters**:
- `environment` (required): Target environment

**Authorized Roles**:
- CodeOwner ✅
- DevOps ✅

**Effects**:
- Trigger deployment workflow
- Post deployment status

---

## 7. Summary Table

| Command | Category | Authorized Roles | Phase |
|---------|----------|------------------|-------|
| `/approve-idea` | State Machine | PM, Architect, CodeOwner | 1 |
| `/ready` | State Machine | PM, Architect* | 1 |
| `/in-progress` | State Machine | Implementer*, PM, CodeOwner | 1 |
| `/request-review` | State Machine | Implementer*, Author*, PM | 1 |
| `/done` | State Machine | CodeOwner, Reviewer* | 1 |
| `/release` | State Machine | CodeOwner, DevOps | 1 |
| `/assign` | Assignment | PM, Architect, CodeOwner, Author* | 1 |
| `/label` | Classification | PM, Architect, CodeOwner, Implementer* | 1 |
| `/estimate` | Classification | PM, Architect | 1 |
| `/help` | Meta | All | 1 |
| `/status` | Meta | All | 1 |
| `/history` | Meta | All | 1 |
| `/audit` | Meta | CodeOwner, PM*, User* | 1 |
| `/move` | Management | PM, CodeOwner | 2 |
| `/close` | Management | Author, PM, CodeOwner | 2 |
| `/request-review` | Assignment | Implementer*, Author* | 1 |
| `/cc` | Assignment | All | 1 |
| `/commit` | Integration | Implementer | 2 |
| `/review` | Integration | Implementer, Author | 2 |
| `/deploy` | Integration | CodeOwner, DevOps | 2 |

*\* = conditional (self-only, if assigned, etc.)*

---

## 8. Error Message Standards

All error messages follow this format:

```
❌ {Error Title}

**Reason**: {Explanation}
**Your Role**: {role}
**Required Roles**: {roles}

**Next Steps**:
1. {Action 1}
2. {Action 2}

**Learn More**: /help {command}
```

---

## 9. Success Message Standards

All success messages follow this format:

```
✅ Command Executed: {command}

**Action**: {What changed}
**Changes**:
- {Change 1}
- {Change 2}

**Next Steps**:
- {Suggested next action}
```

---

**End of Document**

*For implementation details, see [Implementation Guide](20-implementation-guide.md)*  
*For architecture, see [Architecture Paper](../../.context/project/SLASH_COMMANDS_ARCHITECTURE.md)*

