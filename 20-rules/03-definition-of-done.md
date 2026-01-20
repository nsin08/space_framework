# Rule 03: Definition of Done (DoD)

**Purpose:** Exit gate for implementation. PRs CANNOT merge until satisfied.

**Enforcement:** Branch Protection + GitHub Actions

---

## Summary

No PR merges until the Definition of Done is 100% satisfied. This ensures consistent quality.

## The Checklist (ENFORCED)

### Required for ALL PRs

| # | Criterion | Evidence Required |
|---|-----------|------------------|
| 1 | **All acceptance criteria met** | Test names + file paths |
| 2 | **Tests added and passing** | CI green |
| 3 | **No regressions** | Existing tests pass |
| 4 | **Code review approved** | At least 1 reviewer |
| 5 | **CODEOWNER approved** | Required for merge |
| 6 | **PR template complete** | No TODOs or placeholders |
| 7 | **Branch up to date** | Rebased on main |

### Required for Feature PRs

| # | Criterion | Evidence Required |
|---|-----------|------------------|
| 8 | **Documentation updated** | README, API docs |
| 9 | **Linked to Story** | `Closes #<story-id>` |
| 10 | **Evidence mapping** | Each criterion → test |

### Required for Security-Sensitive PRs

| # | Criterion | Evidence Required |
|---|-----------|------------------|
| 11 | **PenTester approved** | Security review |
| 12 | **No secrets exposed** | Secret scan clean |
| 13 | **Dependency scan clean** | No high/critical vulns |

## Evidence Mapping Format (REQUIRED)

Every PR MUST map acceptance criteria to test evidence:

```markdown
## Evidence Mapping

| Criterion | Test | Location | Status |
|-----------|------|----------|--------|
| POST /login returns 200 on valid | test_login_success | tests/auth_test.py:45 | ✅ PASS |
| POST /login returns 401 on invalid | test_login_invalid | tests/auth_test.py:52 | ✅ PASS |
| Token expires after 24 hours | test_token_expiry | tests/auth_test.py:60 | ✅ PASS |
| No secrets in response | test_no_secrets | tests/security_test.py:25 | ✅ PASS |
```

## Examples

### ❌ NOT Done (Incomplete)

```markdown
## Description
Added login endpoint.

## Testing
Tested locally, works fine.

## Checklist
- [x] Code complete
- [ ] Tests added
- [ ] Docs updated
```

**Why it fails:**
- No evidence mapping
- Tests not added
- Docs not updated
- Incomplete checklist

### ✅ Done (Complete)

```markdown
## Description
Implements JWT login endpoint per Story #45.

Closes #45

## Changes
- Added POST /api/auth/login endpoint
- Added JWT token generation
- Added input validation

## Evidence Mapping

| Criterion | Test | Location | Status |
|-----------|------|----------|--------|
| Returns 200 + token on valid | test_login_success | tests/auth_test.py:45 | ✅ |
| Returns 401 on bad password | test_login_invalid | tests/auth_test.py:52 | ✅ |
| Token expires in 24h | test_token_expiry | tests/auth_test.py:60 | ✅ |

## Checklist
- [x] All acceptance criteria met with evidence
- [x] Tests added and passing (23 new tests)
- [x] No regressions (all 156 existing tests pass)
- [x] Documentation updated (API.md)
- [x] PR linked to story (Closes #45)
```

## Enforcement

### Branch Protection Rules

Branch protection is REQUIRED to enforce DoD.

- **Required approvals:** per **Rule 06** (main: 2, develop: 1, release/*: 2, hotfix/*: 1; no self-approval)
- **Require CODEOWNER reviews:** enabled
- **Dismiss stale approvals:** enabled
- **Require branch up to date:** enabled
- **Required status checks:** project CI (`build/tests/lint/security`) + governance checks (e.g., PR validation, file organization)

### Automation Check

See: `70-enforcement/02-enforce-artifact-linking.yml`

When PR is opened/updated:
1. Check for `Closes #<id>` link
2. Verify Story exists and is in correct state
3. Check for evidence mapping table
4. Block merge if any check fails

## Transition

```
┌─────────────┐      DoD Met        ┌─────────────┐
│  IN REVIEW  │ ──────────────────► │    DONE     │
└─────────────┘                     └─────────────┘
      │                                    │
      │ DoD NOT met                        │ Release
      ▼                                    ▼
┌─────────────┐                     ┌─────────────┐
│   REWORK    │                     │  RELEASED   │
└─────────────┘                     └─────────────┘
```

---

**Rule ID:** 03-DEFINITION-OF-DONE  
**Severity:** MANDATORY  
**Navigation:** [Rules Index](00-index.md) | [↑ Framework Home](../README.md)
