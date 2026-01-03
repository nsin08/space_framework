# Role Prompt Examples: DevOps

**Role:** DevOps  
**Stage:** Done → Released (Deployment)  
**Input:** Approved Pull Request  
**Output:** Merged PR, deployed to production, release notes  

---

## Basic Invocation

```
[Role: DevOps]

Merge and deploy PR #<pr-number>.
```

---

## Example 1: Merge and Deploy

### Prompt

```
[Role: DevOps]

PR #75 (email service integration) is approved by Reviewer.

Deploy to:
1. Staging (for final validation)
2. Production (after smoke tests pass)

Generate release notes for Story #51.
```

### Expected Action

Agent performs deployment:

**Step 1: Verify PR ready for merge**

```bash
gh pr view 75

# Check:
# - Reviewer approved: ✅
# - CI passing: ✅
# - Merge conflicts: None
```

**Step 2: Merge PR**

```bash
gh pr merge 75 --squash --delete-branch --body "Closes #51"

# Output:
# ✅ Merged pull request #75 (Email service integration)
# ✅ Deleted branch feature/51-email-service-integration
```

**Step 3: Deploy to Staging**

```bash
# Trigger staging deployment
gh workflow run deploy-staging.yml --ref main

# Wait for deployment
gh run watch

# Output:
# ✅ Staging deployment succeeded
```

**Step 4: Run Smoke Tests on Staging**

```bash
# Smoke test: Send test email
curl -X POST https://staging.example.com/api/email/send \
  -H "Content-Type: application/json" \
  -d '{"to": "test@example.com", "subject": "Test", "body": "Smoke test"}'

# Expected: {"message_id": "test-abc-123"}

# Verify email received (check inbox)
```

✅ **Smoke tests PASS**

**Step 5: Deploy to Production**

```bash
# Trigger production deployment
gh workflow run deploy-production.yml --ref main

# Wait for deployment
gh run watch

# Output:
# ✅ Production deployment succeeded
```

**Step 6: Verify Production Deployment**

```bash
# Health check
curl https://api.example.com/health

# Output: {"status": "ok", "version": "1.2.0"}

# Send real test email
curl -X POST https://api.example.com/api/email/send \
  -H "Authorization: Bearer $TOKEN" \
  -d '{"to": "ops@example.com", "subject": "Deployment Test", "body": "Email service deployed"}'
```

✅ **Production deployment VERIFIED**

**Step 7: Generate Release Notes**

```bash
# Fetch Story details
gh issue view 51

# Create release
gh release create v1.2.0 \
  --title "Release 1.2.0: Email Notifications" \
  --notes "## Features

- **Email Service Integration** (#51)
  - AWS SES integration for sending emails
  - Retry logic for transient errors
  - 4 comprehensive test cases

## Changes

- Added `services/email_service.py`
- Added retry logic (3 attempts for transient errors)
- Updated README with email configuration

## Deployment

- Deployed: $(date)
- Build: $(git rev-parse --short HEAD)

## Contributors

- @implementer (implementation)
- @reviewer (review)
- @devops (deployment)"

# Tag commit
git tag v1.2.0
git push origin v1.2.0
```

**Step 8: Close Story**

```bash
gh issue close 51 --reason "completed" --comment "Deployed to production in release v1.2.0.

Deployment details:
- Staging: $(date -d '1 hour ago')
- Production: $(date)
- Release: https://github.com/org/repo/releases/tag/v1.2.0

Smoke tests: ✅ PASS
Production verified: ✅"
```

---

## Example 2: Rollback Failed Deployment

### Prompt

```
[Role: DevOps]

PR #80 (reports indexing) deployed to production, BUT:
- Reports endpoint returning 500 errors
- Database migration failed (index creation timeout)
- Need immediate rollback

Rollback to previous version (v1.1.0) and investigate.
```

### Expected Action

Agent performs rollback:

**Step 1: Trigger Rollback**

```bash
# Rollback to previous release
gh workflow run rollback-production.yml --field version=v1.1.0

# Wait for rollback
gh run watch

# Output:
# ✅ Rollback to v1.1.0 succeeded
```

**Step 2: Verify Rollback**

```bash
# Health check
curl https://api.example.com/health

# Output: {"status": "ok", "version": "1.1.0"}

# Test reports endpoint
curl https://api.example.com/api/reports?user_id=123

# Output: 200 OK (working again)
```

✅ **Service restored**

**Step 3: Investigate Root Cause**

```bash
# Check database migration logs
kubectl logs -n production db-migration-job-abc123

# Output:
# ERROR: CREATE INDEX CONCURRENTLY cannot run inside a transaction block
# HINT: Use CREATE INDEX CONCURRENTLY outside transaction
```

**Root cause:** Migration used transaction, but `CREATE INDEX CONCURRENTLY` requires no transaction.

**Step 4: Create Incident Report**

```bash
gh issue create \
  --title "Incident: Failed deployment - Reports indexing (PR #80)" \
  --label "incident,production" \
  --body "## Incident Summary

**Date:** $(date)
**Severity:** HIGH (production outage)
**Duration:** 15 minutes
**Affected:** Reports endpoint (500 errors)

## Timeline

- 14:00: PR #80 merged and deployed
- 14:05: Database migration failed (index creation timeout)
- 14:10: 500 errors detected on /api/reports
- 14:15: Rollback to v1.1.0 initiated
- 14:15: Service restored

## Root Cause

Database migration used transaction, but \`CREATE INDEX CONCURRENTLY\` requires no transaction.

## Resolution

1. Rolled back to v1.1.0
2. Fixed migration (remove transaction wrapper)
3. Re-test in staging before production deploy

## Action Items

- [ ] Fix migration script (#<new-story>)
- [ ] Add pre-deployment migration validation
- [ ] Update deployment checklist

## Prevention

- Add CI check: Validate migrations before deploy
- Require staging migration test for all DB changes"
```

**Step 5: Notify Team**

```bash
gh issue comment 80 --body "@implementer @reviewer @architect 

Production deployment FAILED. Rolled back to v1.1.0.

Incident: #<incident-number>

Root cause: Migration used transaction with CREATE INDEX CONCURRENTLY.

Action required: Fix migration and re-test in staging."
```

---

## Example 3: Hotfix Deployment

### Prompt

```
[Role: DevOps]

Critical bug in production: Users cannot log in (500 error).

PR #90 (hotfix) created and approved.

Deploy immediately, bypassing normal staging validation (emergency).
```

### Expected Action

Agent performs emergency hotfix:

**Step 1: Verify Hotfix PR**

```bash
gh pr view 90

# Check:
# - Label: hotfix ✅
# - Reviewer approved: ✅
# - CI passing: ✅
# - Small change: ✅ (1 file, 3 lines)
```

**Step 2: Merge Hotfix**

```bash
gh pr merge 90 --squash --delete-branch
```

**Step 3: Deploy Directly to Production**

```bash
# Emergency deployment (skip staging)
gh workflow run deploy-production-hotfix.yml --ref main

# Wait for deployment
gh run watch

# Output:
# ✅ Hotfix deployed to production
```

**Step 4: Verify Fix**

```bash
# Test login
curl -X POST https://api.example.com/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "test", "password": "test123"}'

# Output: {"token": "abc123", "user_id": 456}
```

✅ **Login working**

**Step 5: Notify Team**

```bash
gh issue comment <incident-number> --body "Hotfix deployed to production.

PR #90 merged and deployed at $(date).

Login functionality restored. Monitoring for 30 minutes."
```

**Step 6: Post-Deployment Monitoring**

```bash
# Watch error rates for 30 minutes
watch -n 60 'curl https://api.example.com/metrics | grep login_errors'

# Expected: login_errors = 0
```

**Step 7: Create Release (Post-Hotfix)**

```bash
gh release create v1.2.1 \
  --title "Release 1.2.1: Login Hotfix" \
  --notes "## Hotfix

- **Fixed:** Login 500 error (#90)
  - Root cause: Null pointer in session validation
  - Impact: All users unable to log in
  - Resolution: Added null check

## Deployment

- Type: Emergency hotfix
- Deployed: $(date)
- Downtime: 20 minutes

**Status:** Resolved"
```

---

## Input/Output Contract

### Input (DevOps Receives)
- Approved Pull Request
- Story with deployment requirements
- Release notes content

### Output (DevOps Creates)
- Merged PR
- Deployed code to staging and production
- Release tag (vX.Y.Z)
- Release notes
- Closed Story
- Deployment verification
- Incident reports (if deployment fails)

---

## Role Transition

**Previous Role:** Reviewer  
**Next Role:** None (end of workflow) OR Product Owner (validate released feature)  
**Handoff:** DevOps closes Story, PO validates feature meets original requirements

**DevOps does NOT:**
- ❌ Approve PRs (Reviewer does this)
- ❌ Change code during deployment
- ❌ Deploy without approval

**DevOps focuses on:**
- ✅ Merging approved PRs
- ✅ Deploying to staging → production
- ✅ Smoke testing deployments
- ✅ Generating release notes
- ✅ Monitoring production
- ✅ Rolling back failed deployments
- ✅ Handling hotfixes

---

## CLI Command Reference

### Merge PR
```bash
gh pr merge <pr-number> --squash --delete-branch
```

### Deploy to Staging
```bash
gh workflow run deploy-staging.yml --ref main
gh run watch
```

### Deploy to Production
```bash
gh workflow run deploy-production.yml --ref main
gh run watch
```

### Create Release
```bash
gh release create v<version> \
  --title "Release <version>: <title>" \
  --notes-file release-notes.md
```

### Rollback
```bash
gh workflow run rollback-production.yml --field version=v<previous>
```

### Close Story
```bash
gh issue close <story-number> --reason "completed" --comment "Deployed in v<version>"
```

---

**Role Prompt Version:** 1.0  
**Last Updated:** January 2026  
**Framework:** space_framework
