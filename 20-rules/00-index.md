# Rules Index

**Purpose:** ENFORCED governance rules. These are not suggestions.

---

## Rule Categories

| #   | Rule                                | File                                                     | Enforcement              |
| --- | ----------------------------------- | -------------------------------------------------------- | ------------------------ |
| 01  | State Machine                       | [01-state-machine.md](01-state-machine.md)               | GitHub Actions           |
| 02  | Definition of Ready                 | [02-definition-of-ready.md](02-definition-of-ready.md)   | GitHub Actions           |
| 03  | Definition of Done                  | [03-definition-of-done.md](03-definition-of-done.md)     | GitHub Actions           |
| 04  | Artifact Linking                    | [04-artifact-linking.md](04-artifact-linking.md)         | GitHub Actions           |
| 05  | Approval Gates                      | [05-approval-gates.md](05-approval-gates.md)             | GitHub Actions           |
| 06  | CODEOWNER Merge                     | [06-codeowner-merge-only.md](06-codeowner-merge-only.md) | Branch Protection        |
| 07  | Branch Naming                       | [07-branch-naming.md](07-branch-naming.md)               | Pre-commit hooks         |
| 08  | PR Hygiene                          | [08-pr-hygiene.md](08-pr-hygiene.md)                     | GitHub Actions           |
| 09  | Versioning                          | [09-versioning.md](09-versioning.md)                     | Release workflow         |
| 10  | AI Agent Boundaries                 | [10-ai-agent-boundaries.md](10-ai-agent-boundaries.md)   | Context scoping          |
| 11  | File Organization & Context Hygiene | [11-file-organization.md](11-file-organization.md)       | GitHub Actions           |
| 12  | Label Taxonomy                      | [12-label-taxonomy.md](12-label-taxonomy.md)             | GitHub Actions (partial) |
| 13  | GitHub Workflow Integration         | [13-github-workflow.md](13-github-workflow.md)           | GitHub Actions           |

## Enforcement Philosophy

```
┌─────────────────────────────────────────────────────────────────┐
│  ENFORCEMENT > GUIDANCE                                         │
│                                                                 │
│  If a rule can be bypassed, it's not a rule—it's a suggestion. │
│                                                                 │
│  Every rule in this folder is ENFORCED by automation.          │
└─────────────────────────────────────────────────────────────────┘
```

## Violation Handling

| Violation           | System Response                   |
| ------------------- | --------------------------------- |
| Skip state          | Transition blocked, comment added |
| Missing DoR         | Cannot move to Ready              |
| Missing DoD         | Cannot merge                      |
| Orphan PR           | Merge blocked                     |
| Wrong approver      | Label removed, alert sent         |
| Non-CODEOWNER merge | Branch protection blocks          |

---

**Navigation:** [↑ Framework Home](../README.md)
