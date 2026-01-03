# Rule 06: CODEOWNER Merge Only

**Purpose:** Only CODEOWNER can merge PRs. Critical control point.

**Enforcement:** Branch Protection + GitHub Actions

---

## Summary

Merge authority is EXCLUSIVELY held by CODEOWNER. No exceptions. This is the critical control that ensures quality.

## The Rule (ABSOLUTE)

```
┌──────────────────────────────────────────────────────────────────────┐
│                                                                      │
│   🟢 CODEOWNER = ONLY role that can merge                             │
│                                                                      │
│   ❌ Implementer CANNOT merge (even own PR)                           │
│   ❌ Reviewer CANNOT merge (can only approve)                         │
│   ❌ PM CANNOT merge                                                  │
│   ❌ Architect CANNOT merge                                           │
│   ❌ AI Agent CANNOT merge                                            │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

## CODEOWNER Responsibilities

### Pre-Merge Checklist

1. [ ] All required reviews approved
2. [ ] CI/CD status checks passing
3. [ ] Evidence mapping complete in PR
4. [ ] No unresolved conversations
5. [ ] Branch up to date with main
6. [ ] DoD checklist satisfied
7. [ ] Security scans clean (if applicable)

### CODEOWNER MUST Verify

| Check | Action |
|-------|--------|
| **Tests exist** | Each criterion has corresponding test |
| **Tests pass** | CI is green |
| **Docs updated** | README/API docs reflect changes |
| **No secrets** | No credentials/tokens in code |
| **No regressions** | Existing functionality preserved |

## CODEOWNERS File Setup

```
# .github/CODEOWNERS

# Default - applies to all files
* @org/codeowners

# Specific paths can have different owners
docs/** @org/docs-team @org/codeowners
src/auth/** @org/security-team @org/codeowners
.github/** @org/devops @org/codeowners
```

## Branch Protection Configuration

```yaml
# Settings > Branches > main
protection_rules:
  require_pull_request:
    required_approving_review_count: 1
    require_code_owner_reviews: true  # CRITICAL
    dismiss_stale_reviews: true
    require_last_push_approval: false
  
  require_status_checks:
    strict: true
    contexts:
      - "tests"
      - "lint"
      - "security-scan"
  
  restrictions:
    users: []  # No direct push
    teams: []
```

## Why This Matters

| Without This Rule | With This Rule |
|------------------|----------------|
| Anyone can merge untested code | Only CODEOWNER after verification |
| Quality inconsistent | Consistent quality gate |
| No accountability | Clear accountability |
| Secrets can slip through | Final check before merge |
| Regressions reach production | Caught before merge |

## Merge Workflow

```
┌──────────────────────────────────────────────────────────────────────┐
│                         MERGE FLOW                                   │
│                                                                      │
│   IC opens PR ──► Reviewer approves ──► CODEOWNER verifies ──► Merge   │
│       │              │                     │                    │     │
│       ▼              ▼                     ▼                    ▼     │
│   Evidence        Code review          Pre-merge            Squash   │
│   mapped          done                 checklist            merge    │
│                                                                      │
│   ❌ Cannot merge own PR                                             │
│   ❌ Cannot skip reviewer                                            │
│   ❌ Cannot merge with failing CI                                    │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

---

**Rule ID:** 06-CODEOWNER-MERGE-ONLY  
**Severity:** ABSOLUTE  
**Navigation:** [Rules Index](00-index.md) | [↑ Framework Home](../README.md)
