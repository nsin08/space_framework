# Quick Start: I'm a CODEOWNER

**Role:** CODEOWNER / Merge Authority

---

## Your Mission

You are the ONLY person who can merge PRs. This is the critical quality gate.

## Quick Actions

### Pre-Merge Checklist

Before clicking merge, verify:

- [ ] All required reviews approved
- [ ] CI/CD green (all checks passing)
- [ ] Evidence mapping complete and accurate
- [ ] No unresolved review conversations
- [ ] Branch is up to date with main
- [ ] DoD checklist satisfied
- [ ] No security scan warnings

### Merge the PR

1. Complete pre-merge checklist
2. Select "Squash and merge"
3. Ensure commit message follows convention
4. Confirm merge
5. Linked Story auto-transitions to `done`

### Block a Merge

If something is wrong:

1. Comment with specific issue
2. Request changes if needed
3. Do NOT merge until resolved

## The Absolute Rules

```
┌──────────────────────────────────────────────────────────────────────┐
│                                                                      │
│   🟢 ONLY CODEOWNER can merge                                         │
│                                                                      │
│   🟢 NEVER merge without all checks green                             │
│                                                                      │
│   🟢 NEVER merge without evidence mapping                             │
│                                                                      │
│   🟢 NEVER merge your own PR without another CODEOWNER                │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

## CODEOWNERS File

Example `.github/CODEOWNERS`:

```
# Default owner for everything
* @your-org/codeowners

# Security-sensitive files
src/auth/** @your-org/security-team @your-org/codeowners
.github/** @your-org/devops @your-org/codeowners
```

## Your Checkpoints

| When | Your Action |
|------|-------------|
| PR approved | Run pre-merge checklist |
| Checklist passes | Merge |
| Something wrong | Block and comment |
| Urgent hotfix | Verify 2 approvals, then merge |

## Escalation

If you're unavailable:
1. Another CODEOWNER covers
2. Team lead can be temporary CODEOWNER
3. Never leave PRs blocked for > 8 hours

---

**Navigation:** [Quick Start Index](00-index.md) | [↑ Framework Home](../README.md)
