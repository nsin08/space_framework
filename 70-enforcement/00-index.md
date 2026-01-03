# Enforcement Index

**Purpose:** GitHub Actions that enforce governance rules.

---

## Available Workflows

| # | Workflow | File | Enforces |
|---|----------|------|----------|
| 01 | State Machine | [01-enforce-state-machine.yml](01-enforce-state-machine.yml) | Rule 01 |
| 02 | Artifact Linking | [02-enforce-artifact-linking.yml](02-enforce-artifact-linking.yml) | Rule 04 |
| 03 | Approval Gates | [03-enforce-approval-gates.yml](03-enforce-approval-gates.yml) | Rule 05 |
| 04 | Audit Logger | [04-audit-logger.yml](04-audit-logger.yml) | All events |
| 05 | Security Gate | [05-security-gate.yml](05-security-gate.yml) | Security PRs |

## Installation

Copy workflows to `.github/workflows/` in your project repository.

---

**Navigation:** [↑ Framework Home](../README.md)
