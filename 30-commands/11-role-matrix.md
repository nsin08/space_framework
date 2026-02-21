# Slash Commands: Role-Based Access Control (RBAC) Matrix

**Version**: 1.0  
**Last Updated**: January 22, 2026  
**Related**: [Command Taxonomy](10-command-taxonomy.md)

---

## Overview

This document defines which roles can execute which slash commands, including conditional access rules and role hierarchy.

---

## 1. Role Definitions

### PM (Product Owner)
- Owns roadmap, prioritization, and workflow orchestration
- Can approve ideas, move issues to Ready, assign work

### Architect
- Owns technical design and feasibility validation
- Can approve ideas and validate readiness (with limitations)

### Implementer (Developer)
- Owns implementation and code quality
- Can move to In Progress, request review, start work

### Reviewer
- Owns code review and quality gates
- Can request reviews on their assigned PRs, mark as done

### CodeOwner
- Owns repository, deployment, and administrative actions
- Can execute all commands

### DevOps
- Owns deployment and infrastructure
- Can execute deployment and release commands

---

## 2. RBAC Matrix (Phase 1: Core Commands)

### State Machine Commands

```yaml
State Machine Commands:
  
  /approve-idea:
    authorized_roles:
      - PM: "Can approve any idea"
      - Architect: "Can approve any idea"
      - CodeOwner: "Can approve any idea"
    conditional: []
    denied_roles:
      - Implementer: "❌ Not authorized"
      - Reviewer: "❌ Not authorized"
  
  /ready:
    authorized_roles:
      - PM: "Can move any issue to Ready"
    conditional:
      - Architect: "Only self-assigned or own ideas"
    denied_roles:
      - Implementer: "❌ Not authorized"
      - Reviewer: "❌ Not authorized"
      - CodeOwner: "Can execute but prefer PM"
  
  /in-progress:
    authorized_roles:
      - PM: "Can move any assigned issue"
      - CodeOwner: "Can move any issue"
    conditional:
      - Implementer: "Only self-assigned issue"
    denied_roles:
      - Reviewer: "❌ Not authorized"
      - Architect: "❌ Not authorized (they don't implement)"
  
  /request-review:
    authorized_roles:
      - Implementer: "If self-assigned"
      - PM: "Can request review on any PR"
    conditional:
      - Reviewer: "Only on assigned PRs"
    denied_roles: []
  
  /done:
    authorized_roles:
      - CodeOwner: "Can mark any issue as done"
    conditional:
      - Reviewer: "Only if PR is approved and assigned to review"
    denied_roles:
      - Implementer: "❌ Not authorized (reviewer must approve)"
      - PM: "❌ Not authorized"
  
  /release:
    authorized_roles:
      - CodeOwner: "Can release to any environment"
      - DevOps: "Can release to staging/prod"
    denied_roles:
      - Implementer: "❌ Not authorized"
      - PM: "❌ Not authorized"
```

---

### Assignment & Routing Commands

```yaml
Assignment Commands:
  
  /assign:
    authorized_roles:
      - PM: "Can assign to anyone"
      - Architect: "Can assign to anyone"
      - CodeOwner: "Can assign to anyone"
    conditional:
      - Implementer: "Can self-assign only"
      - Reviewer: "Can self-assign only"
      - AnyUser: "Can self-assign via @me"
  
  /request-review:
    authorized_roles:
      - Implementer: "On own PR"
      - PM: "On any PR"
    conditional:
      - Reviewer: "On assigned PR only"
  
  /cc:
    authorized_roles:
      - AnyUser: "All users can cc others"
    conditional: []
    denied_roles: []
```

---

### Classification Commands

```yaml
Classification Commands:
  
  /label:
    authorized_roles:
      - PM: "Can apply any label"
      - Architect: "Can apply any label"
      - CodeOwner: "Can apply any label"
    conditional:
      - Implementer: "Can only label self-assigned issues"
    denied_roles:
      - Reviewer: "❌ Not authorized"
  
  /estimate:
    authorized_roles:
      - PM: "Can estimate any story"
      - Architect: "Can estimate any story"
    conditional: []
    denied_roles:
      - Implementer: "❌ Not authorized"
      - Reviewer: "❌ Not authorized"
      - CodeOwner: "Can estimate but prefer PM/Architect"
  
  /milestone:
    authorized_roles:
      - PM: "Can assign to any milestone"
      - CodeOwner: "Can assign to any milestone"
    conditional: []
    denied_roles:
      - Implementer: "❌ Not authorized"
```

---

### Meta Commands

```yaml
Meta Commands:
  
  /help:
    authorized_roles:
      - AnyUser: "All users can request help"
  
  /status:
    authorized_roles:
      - AnyUser: "All users can check status"
  
  /history:
    authorized_roles:
      - AnyUser: "Can view command history on issue"
  
  /audit:
    authorized_roles:
      - CodeOwner: "Can audit any user"
    conditional:
      - PM: "Can audit themselves"
      - AnyUser: "Can audit themselves (@me)"
    denied_roles:
      - Implementer: "❌ Cannot audit others"
```

---

## 3. Role Resolution Algorithm

When a user executes a command, the system determines their role in this order:

```python
def get_user_role(user, issue, repo):
    # 1. Check GitHub Teams (primary)
    #    Look for @org/team-role-{name}
    for team in github.teams():
        if user in team:
            role = extract_role_from_team_name(team)
            return role  # Priority: CodeOwner > PM > Architect > Implementer > Reviewer
    
    # 2. Check CODEOWNERS file (fallback)
    if user in CODEOWNERS[issue.files]:
        return "CodeOwner"
    
    # 3. Check issue assignment (context)
    if issue.assignee == user:
        return "Implementer"
    
    # 4. Check PR authorship (context)
    if issue.pr and issue.pr.author == user:
        return "Implementer"  # Authors can act as implementers
    
    # 5. Check if assigned as reviewer (context)
    if issue.pr and user in issue.pr.requested_reviewers:
        return "Reviewer"
    
    # 6. Default: Contributor (limited access)
    return "Contributor"

def extract_role_from_team_name(team_name):
    # team_name = "org/team-role-pm"
    # return = "PM"
    import re
    match = re.search(r'role-(\w+)', team_name)
    if match:
        return match.group(1).upper()
    return None
```

---

## 4. Role Hierarchy

For commands that multiple roles can execute, here's the priority order:

```
┌─────────────────────────────────────────────┐
│ CodeOwner (all commands)                    │
├─────────────────────────────────────────────┤
│ PM (most workflow commands)                 │
├─────────────────────────────────────────────┤
│ Architect (validation & approval)           │
├─────────────────────────────────────────────┤
│ Implementer (development & PR commands)     │
├─────────────────────────────────────────────┤
│ Reviewer (review commands)                  │
├─────────────────────────────────────────────┤
│ Contributor (meta commands only)            │
└─────────────────────────────────────────────┘
```

**Rules**:
1. Higher-tier roles inherit lower-tier permissions
2. Conditional access (self-only, assigned-only) applies regardless of tier
3. CodeOwner overrides all restrictions

---

## 5. Permission Denied: Recovery Paths

When a user receives "Permission Denied", they see the recovery path:

### Example 1: Implementer tries `/ready`
```
❌ Permission Denied: /ready

**Your Role**: Implementer
**Required Roles**: PM, Architect

**Next Steps**:
1. Ask @sachshar (PM) to run: /ready
2. Ask @architect-user (Architect) to run: /ready
3. Request PM role assignment from @nsin08
```

### Example 2: Reviewer tries `/estimate`
```
❌ Permission Denied: /estimate

**Your Role**: Reviewer
**Required Roles**: PM, Architect

**Why**: Estimation is a PM/Architect responsibility

**Workaround**: Add comment with estimate, PM will execute: /estimate 8
```

---

## 6. Special Cases

### 6.1 Self-Assignment
Users can always assign themselves:

```yaml
/assign @me     # Always succeeds, regardless of role
```

### 6.2 Self-Audit
Users can always view their own audit history:

```yaml
/audit @me      # Always succeeds
/audit @me --limit 20
```

### 6.3 Conditional Based on Assignment
Some commands work if user is the assignee:

```yaml
/in-progress
├─ Implementer: ✅ Works if self-assigned
├─ PM: ✅ Works on any assigned issue
├─ CodeOwner: ✅ Works on any assigned issue
└─ Other: ❌ Permission denied
```

### 6.4 Conditional Based on PR Author
Some commands work if user is the PR author:

```yaml
/request-review
├─ Author: ✅ Works on own PR
├─ Implementer: ✅ Works on assigned issue
└─ PM: ✅ Works on any PR
```

---

## 7. Enterprise & Custom Role Support (Future)

For organizations with custom roles:

```yaml
# Extensible RBAC (Phase 3+)
custom_roles:
  Team Lead:
    inherits: [PM, Implementer]
    commands:
      - /assign
      - /label
      - /move
      - /in-progress
      - /request-review
  
  QA Engineer:
    inherits: [Reviewer]
    commands:
      - /label
      - /request-review
      - /report-bug (custom)
```

---

## 8. RBAC Testing Checklist

When implementing RBAC, test these scenarios:

- [ ] PM can execute state machine commands
- [ ] Implementer cannot execute `/approve-idea`
- [ ] Implementer can `/in-progress` on self-assigned issue only
- [ ] CodeOwner can execute all commands
- [ ] `/audit @me` works for all roles
- [ ] `/cc @user` works for all roles
- [ ] GitHub Teams lookup works (primary method)
- [ ] CODEOWNERS fallback works if Teams fails
- [ ] Role inheritance works (CodeOwner overrides all)
- [ ] Error message shows recovery path
- [ ] Audit log records denied commands

---

## 9. Audit Trail Format

Every command execution (success or failure) is logged:

```json
{
  "timestamp": "2026-01-22T14:30:45Z",
  "actor": "@sachshar",
  "role": "PM",
  "command": "/ready",
  "issue": 30,
  "parameters": {},
  "status": "SUCCESS",
  "message": "Issue transitioned: Approved → Ready",
  "duration_ms": 523
}
```

---

## 10. Summary Table

| Command | PM | Architect | Implementer | Reviewer | CodeOwner | Contributor |
|---------|----|-----------| ------------|----------|-----------|-------------|
| `/approve-idea` | ✅ | ✅ | ❌ | ❌ | ✅ | ❌ |
| `/ready` | ✅ | ⚠️ | ❌ | ❌ | ✅ | ❌ |
| `/in-progress` | ✅ | ❌ | ⚠️ | ❌ | ✅ | ❌ |
| `/request-review` | ✅ | ❌ | ⚠️ | ⚠️ | ✅ | ❌ |
| `/done` | ❌ | ❌ | ❌ | ⚠️ | ✅ | ❌ |
| `/release` | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ |
| `/assign` | ✅ | ✅ | ⚠️ | ⚠️ | ✅ | ❌ |
| `/label` | ✅ | ✅ | ⚠️ | ❌ | ✅ | ❌ |
| `/estimate` | ✅ | ✅ | ❌ | ❌ | ✅ | ❌ |
| `/review` | ✅ | ❌ | ⚠️ | ⚠️ | ✅ | ❌ |
| `/help` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `/status` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `/history` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `/audit` | ⚠️ | ❌ | ❌ | ❌ | ✅ | ❌ |
| `/cc` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

**Legend**: ✅ = Full access | ⚠️ = Conditional | ❌ = Denied

---

**End of Document**

*For command details, see [Command Taxonomy](10-command-taxonomy.md)*  
*For implementation, see [Implementation Guide](20-implementation-guide.md)*

