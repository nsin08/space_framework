# Enforcement Index

**Purpose:** GitHub Actions that enforce governance rules.

---

## Available Workflows

| #   | Workflow                    | File                                                               | Enforces                                                |
| --- | --------------------------- | ------------------------------------------------------------------ | ------------------------------------------------------- |
| 01  | State Machine               | [01-enforce-state-machine.yml](01-enforce-state-machine.yml)       | Rule 01: State Transitions                              |
| 02  | Artifact Linking            | [02-enforce-artifact-linking.yml](02-enforce-artifact-linking.yml) | Rule 04: Epic→Story→PR Chain                            |
| 03  | Approval Gates              | [03-enforce-approval-gates.yml](03-enforce-approval-gates.yml)     | PR Review Requirements                                  |
| 04  | Audit Logger                | [04-audit-logger.yml](04-audit-logger.yml)                         | All Governance Events                                   |
| 05  | Security Gate               | [05-security-gate.yml](05-security-gate.yml)                       | Security Validation                                     |
| 06  | PR Validation               | [06-pr-validation.yml](06-pr-validation.yml)                       | Rule 05: PR Hygiene                                     |
| 07  | Issue Validation            | [07-issue-validation.yml](07-issue-validation.yml)                 | Rule 02: Issue Quality                                  |
| 08  | Branch Protection           | [08-branch-protection.yml](08-branch-protection.yml)               | Rule 01: Merge Requirements                             |
| 09  | Code Quality                | [09-code-quality.yml](09-code-quality.yml)                         | Rule 03: Tests & Docs                                   |
| 10  | Release Automation          | [10-release-automation.yml](10-release-automation.yml)             | Rule 06: Versioning                                     |
| 11  | Security Checks             | [11-security-checks.yml](11-security-checks.yml)                   | Secrets & Vulnerabilities                               |
| 12  | Epic/Story Tracking         | [12-epic-story-tracking.yml](12-epic-story-tracking.yml)           | Rule 04: Issue Hierarchy                                |
| 13  | Definition of Ready         | [13-definition-of-ready.yml](13-definition-of-ready.yml)           | Rule 02: DoR Checklist                                  |
| 14  | Definition of Done          | [14-definition-of-done.yml](14-definition-of-done.yml)             | Rule 03: DoD Checklist                                  |
| 15  | Labeling Standard           | [15-labeling-standard.yml](15-labeling-standard.yml)               | Label Consistency                                       |
| 16  | Commit Linting              | [16-commit-lint.yml](16-commit-lint.yml)                           | Conventional Commits                                    |
| 17  | File Organization           | [17-file-organization.yml](17-file-organization.yml)               | Rule 11: File Placement & Context Hygiene               |
| 18  | GitHub Workflow Integration | [18-github-workflow.yml](18-github-workflow.yml)                   | Rule 13: PR Routing, State Transitions, Auto-Assignment |

## Installation

Copy workflows to `.github/workflows/` in your project repository.

## Workflow Categories

### Governance & State Machine

- 01-enforce-state-machine.yml
- 03-enforce-approval-gates.yml
- 08-branch-protection.yml

### Artifact Linking & Traceability

- 02-enforce-artifact-linking.yml
- 12-epic-story-tracking.yml

### Quality Gates

- 13-definition-of-ready.yml
- 14-definition-of-done.yml
- 09-code-quality.yml

### PR & Code Review

- 06-pr-validation.yml
- 07-issue-validation.yml
- 15-labeling-standard.yml
- 16-commit-lint.yml

### Security & Compliance

- 05-security-gate.yml
- 11-security-checks.yml

### Release & Deployment

- 10-release-automation.yml

### Monitoring & Audit

- 04-audit-logger.yml

---

**Navigation:** [↑ Framework Home](../README.md)
