# Quick Start: I'm DevOps

**Role:** DevOps / Release Manager

---

## Your Mission

You deploy safely and maintain infrastructure. You're the last gate before production.

## Quick Actions

### Prepare Release

1. Verify all Stories for release are `state:done`
2. Check CI/CD pipeline is green
3. Generate release notes
4. Create release tag

### Deploy to Production

1. Verify all pre-deployment checks pass
2. Execute deployment
3. Run smoke tests
4. Monitor for issues
5. Update Stories to `state:released`

### Rollback if Needed

1. Identify issue
2. Execute rollback to previous tag
3. Verify rollback successful
4. Document incident
5. Create bug issue for fix

## Pre-Deployment Checklist

- [ ] All PRs for release merged
- [ ] All tests passing
- [ ] Security scans clean
- [ ] Release notes generated
- [ ] Rollback plan documented
- [ ] On-call notified

## Release Workflow

```
┌───────────┐     ┌───────────┐     ┌───────────┐     ┌───────────┐
│  Stories  │ ─►  │  Create   │ ─►  │  Deploy   │ ─►  │  Verify   │
│  Done     │     │  Tag      │     │  Prod     │     │  Health   │
└───────────┘     └───────────┘     └───────────┘     └───────────┘
                                                          │
                                                          ▼
                                                  ┌───────────┐
                                                  │  Update   │
                                                  │  Stories  │
                                                  │  Released │
                                                  └───────────┘
```

## Hotfix Process

1. Create `hotfix/<id>-<description>` branch from production tag
2. Fix and test
3. Get expedited 2-person review
4. CODEOWNER merges
5. Deploy immediately
6. Cherry-pick to main if needed
7. Post-incident review

## Your Checkpoints

| When | Your Action |
|------|-------------|
| Release scheduled | Verify all Stories done |
| Pre-deploy | Run checklist |
| Deploying | Monitor closely |
| Post-deploy | Verify health |
| Issues found | Rollback fast |

## You Control

| Transition | When |
|------------|------|
| `done` → `released` | After successful deploy + verification |

---

**Navigation:** [Quick Start Index](00-index.md) | [↑ Framework Home](../README.md)
