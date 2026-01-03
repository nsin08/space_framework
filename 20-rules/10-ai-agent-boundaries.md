# Rule 10: AI Agent Boundaries

**Purpose:** Define what AI agents CAN and CANNOT do. Hard limits.

**Enforcement:** Agent prompt constraints + Audit logging

---

## Summary

AI agents operate within strict boundaries. These are HARD LIMITS enforced by prompt design and audit logging.

## What AI Agents CAN Do

### ✅ Permitted Actions

| Action | Conditions |
|--------|------------|
| **Read issues** | Any public/accessible issue |
| **Create issues** | Following templates |
| **Create branches** | Following naming convention |
| **Write code** | Within assigned Story scope |
| **Push commits** | To feature branches only |
| **Open PRs** | Linked to assigned Story |
| **Add comments** | Factual, relevant |
| **Run tests** | Local/CI tests |
| **Generate docs** | Per Story requirements |
| **Request reviews** | After PR complete |

### ✅ Recommendations

| Recommendation | Target |
|----------------|--------|
| Suggest architecture | Architect decides |
| Suggest tests | Reviewer validates |
| Suggest security fixes | PenTester approves |
| Suggest performance | Measurable evidence |

## What AI Agents CANNOT Do

### ❌ Hard Limits (ABSOLUTE)

| Action | Reason |
|--------|--------|
| **Merge PRs** | CODEOWNER only |
| **Approve PRs** | Human judgment required |
| **Skip state machine** | Workflow integrity |
| **Self-assign reviews** | Segregation of duties |
| **Modify CODEOWNERS** | Security critical |
| **Modify CI/CD** | Security critical |
| **Modify .github/** | Security critical |
| **Access secrets** | Security critical |
| **Deploy** | DevOps only |
| **Delete branches** | Human decision |
| **Force push** | History integrity |
| **Disable protections** | Security critical |

### ❌ Scope Violations

| Violation | Correct Action |
|-----------|---------------|
| Work outside assigned Story | Stop, request assignment |
| Implement non-goals | Stop, clarify with PO |
| Add unrequested features | Stop, create new Story |
| Change architecture | Stop, consult Architect |
| Modify security code | Stop, request PenTester |

## Role Mapping

| When acting as... | AI can... | AI cannot... |
|-------------------|-----------|-------------|
| **Implementer** | Write code, tests, docs | Approve, merge |
| **Reviewer** | Comment, suggest | Approve, merge |
| **Tech Lead** | Break down requirements | Approve production |
| **Any Role** | Recommend | Override humans |

## Enforcement Mechanisms

### 1. Prompt Constraints

Every AI agent loads shared context with hard limits:

```markdown
## You MUST NOT (HARD CONSTRAINTS)

- Merge PRs (CODEOWNER only)
- Approve PRs (human required)
- Skip workflow states
- Modify security-sensitive files
- Access or expose secrets
- Deploy to production
```

### 2. Audit Logging

All AI actions are logged:

```json
{
  "timestamp": "2024-01-15T10:30:00Z",
  "agent": "copilot",
  "action": "push_commit",
  "branch": "feature/42-jwt-login",
  "story": "#42",
  "files_changed": ["src/auth/login.ts"],
  "result": "success"
}
```

### 3. Automated Blocks

| Trigger | Block |
|---------|-------|
| AI pushes to main | Rejected by branch protection |
| AI modifies .github/ | Flagged for review |
| AI attempts merge | API permission denied |
| AI skips review | PR blocked |

## Escalation Path

When AI encounters blocked action:

```
1. AI recognizes limit
2. AI documents why action needed
3. AI requests human intervention
4. Human takes action
5. AI continues within bounds
```

## Output Format When Blocked

```markdown
## 🛑 Action Blocked

**Attempted:** Merge PR #123
**Reason:** AI agents cannot merge. CODEOWNER required.
**Next Step:** Request @codeowner to merge if DoD satisfied.
```

---

**Rule ID:** 10-AI-AGENT-BOUNDARIES  
**Severity:** ABSOLUTE  
**Navigation:** [Rules Index](00-index.md) | [↑ Framework Home](../README.md)
