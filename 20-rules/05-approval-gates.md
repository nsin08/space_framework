# Rule 05: Approval Gates

**Purpose:** Define who can approve what. Prevents unauthorized state transitions.

**Enforcement:** GitHub Actions + Branch Protection

---

## Summary

Every state transition requires approval from an authorized role. Role verification is system-enforced.

## Approval Matrix

| Transition | Required Approver | Backup Approver |
|------------|------------------|------------------|
| Idea → Approved | Client | Sponsor |
| Approved → Ready | Architect | Tech Lead |
| Ready → In Progress | PM | Team Lead |
| In Progress → In Review | IC (self-transition) | N/A |
| In Review → Done | CODEOWNER | Lead CODEOWNER |
| Done → Released | DevOps | Release Manager |
| Any → Rejected | Client, PM | N/A |
| Any → Blocked | Any Team Member | N/A |

## PR Approval Requirements

### Standard PRs (by target branch)

| Target branch | Approvals | Notes |
|--------------|----------:|------|
| `develop` | 1 | Dismiss stale approvals; require CI checks |
| `main` | 2 | No self-approval; require CI checks (build/tests/lint/security) |
| `release/*` | 2 | Stabilization gate; full test suite |
| `hotfix/*` | 1 | Emergency path; incident-only |

**All protected branches:**
- Require PRs before merging
- Dismiss stale approvals
- Require branch up to date
- Require CODEOWNER reviews (recommended)

### Security-Sensitive PRs

| Requirement | Minimum |
|-------------|--------|
| Reviewers | 1 reviewer + CODEOWNER + PenTester |
| Path match | `**/security/**`, `**/auth/**`, `**/crypto/**` |

### Infrastructure PRs

| Requirement | Minimum |
|-------------|--------|
| Reviewers | 1 reviewer + CODEOWNER + DevOps |
| Path match | `.github/**`, `**/deploy/**`, `**/infra/**` |

## Role Identification

Roles are determined from:

1. **CODEOWNERS file** - Maps paths to GitHub usernames/teams
2. **GitHub Teams** - Membership in defined teams
3. **Issue assignees** - Current assignment on linked Story

### Example CODEOWNERS

```
# Default owner
* @org/codeowners

# Security-sensitive
src/auth/** @org/security-team
src/crypto/** @org/security-team

# Infrastructure
.github/** @org/devops
deploy/** @org/devops
```

## Enforcement

See: `70-enforcement/03-enforce-approval-gates.yml`

```yaml
name: Enforce Approval Gates

on:
  pull_request_review:
    types: [submitted]

jobs:
  check-approver:
    runs-on: ubuntu-latest
    steps:
      - name: Verify approver authorization
        uses: actions/github-script@v7
        with:
          script: |
            const { data: reviews } = await github.rest.pulls.listReviews({
              owner: context.repo.owner,
              repo: context.repo.repo,
              pull_number: context.payload.pull_request.number
            });
            
            const approvals = reviews.filter(r => r.state === 'APPROVED');
            const codeownerApproved = /* check CODEOWNER file */;
            
            if (!codeownerApproved) {
              core.setFailed('CODEOWNER approval required');
            }
```

## Segregation of Duties

| Restriction | Enforcement |
|-------------|-------------|
| IC cannot approve own PR | Enforced by workflow + branch protection |
| IC cannot merge own PR | CODEOWNER must merge |
| CODEOWNER cannot be IC for same Story | Automation blocks |
| Client cannot mark own Idea as Approved | Automation blocks |

## Escalation Path

When primary approver unavailable:

1. Wait up to **4 business hours**
2. Escalate to backup approver
3. If backup unavailable, escalate to Tech Lead
4. Document escalation in issue comments

---

**Rule ID:** 05-APPROVAL-GATES  
**Severity:** MANDATORY  
**Navigation:** [Rules Index](00-index.md) | [↑ Framework Home](../README.md)
