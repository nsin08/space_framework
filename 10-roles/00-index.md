# Roles Index

**Purpose:** Structured AI agent prompts for each workflow role.

---

## How to Use

### For AI Agents

1. **Always load shared context first:** `00-shared-context.md`
2. **Then load your role:** `05-implementer.md`, `06-reviewer.md`, etc.
3. **Follow the prompt structure exactly**

### Invocation Pattern

```markdown
[Role: Implementer]

Load context:
- 10-roles/00-shared-context.md
- 10-roles/05-implementer.md
- 20-rules/03-definition-of-done.md

Task: <your specific task>
```

## Role Files

| # | Role | File | Workflow Stage |
|---|------|------|---------------|
| 00 | Shared Context | [00-shared-context.md](00-shared-context.md) | ALL (prefix for all roles) |
| 01 | Client | [01-client.md](01-client.md) | Idea submission |
| 02 | Product Owner | [02-product-owner.md](02-product-owner.md) | Requirements |
| 03 | Project Manager | [03-project-manager.md](03-project-manager.md) | Coordination |
| 04 | Architect | [04-architect.md](04-architect.md) | Validation |
| 05 | Implementer | [05-implementer.md](05-implementer.md) | Development |
| 06 | Reviewer | [06-reviewer.md](06-reviewer.md) | Code review |
| 07 | DevOps | [07-devops.md](07-devops.md) | Deployment |
| 08 | PenTester | [08-pentester.md](08-pentester.md) | Security |
| 09 | CODEOWNER | [09-codeowner.md](09-codeowner.md) | Merge authority |

## Role Workflow

```
01-Client ──→ 02-PO ──→ 04-Architect ──→ 03-PM ──→ 05-Implementer ──→ 06-Reviewer ──→ 09-CODEOWNER ──→ 07-DevOps
  (Idea)     (Spec)    (Validate)     (Assign)   (Build)          (Review)       (Merge)         (Deploy)
```

---

**Navigation:** [↑ Framework Home](../README.md)
