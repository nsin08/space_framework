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

These map directly to GitHub Branch Protection / Rulesets.

**Override/bypass:** repo owner (`@nsin08`) only.

### main (production)
- Block direct pushes: ✅
- Block force pushes + deletions: ✅
- Require PR before merging: ✅
- Required approvals: ✅ `2` (no self-approval)
- Require CODEOWNER reviews: ✅
- Dismiss stale approvals: ✅
- Require branch up to date: ✅
- Required status checks: ✅ `build`, `tests`, `lint`, `security`
- Restrict who can push: ✅ maintainers only
- Require linear history: ✅

### develop (integration)
- Block direct pushes: ✅
- Block force pushes: ✅
- Require PR before merging: ✅
- Required approvals: ✅ `1`
- Dismiss stale approvals: ✅
- Require branch up to date: ✅
- Required status checks: ✅ `build`, `unit`, `lint`
- Restrict who can push: ✅ maintainers/seniors only

### release/* (stabilization)
- Block direct pushes: ✅
- Block force pushes + deletions: ✅
- Require PR before merging: ✅
- Required approvals: ✅ `2`
- Dismiss stale approvals: ✅
- Require branch up to date: ✅
- Required status checks: ✅ full test suite
- Restrict who can push: ✅ release managers only

### hotfix/* (emergency)
- Block direct pushes: ✅ (break-glass only)
- Block force pushes: ✅
- Require PR before merging: ✅
- Required approvals: ✅ `1` (incident only)
- Require branch up to date: ✅
- Required status checks: ✅ `build`, `tests`
- Restrict who can push: ✅ maintainers only

### feature/* (dev branches)
- No protection (direct pushes + force pushes allowed)
- All merges go via PR into `develop` (process rule)

**Merge method (repo setting; not branch protection):**
- Allow merge commits: ❌
- Allow squash merging: ✅
- Allow rebase merging: ✅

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
