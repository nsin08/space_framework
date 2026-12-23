# GitHub Workflow Migration Guide

**Purpose:** Migrate existing project to Rule 13 (GitHub Workflow Integration)  
**Audience:** Teams adopting space_framework in existing repositories  
**Outcome:** Smooth transition to automated workflow with minimal disruption

---

## Pre-Migration Assessment

Run this checklist before starting migration:

### Current State Check

- [ ] **Are you using GitHub Issues?** (If no, start with adoption guide instead)
- [ ] **Are you using GitHub Projects?** (Document current board structure)
- [ ] **Do you have a CODEOWNERS file?** (Audit current owners)
- [ ] **What merge strategy do you use?** (Merge commits / Squash / Rebase)
- [ ] **Do PRs link to Issues?** (Check last 10 PRs)
- [ ] **Do you have existing labels?** (Export current label list)
- [ ] **Are branches protected?** (Document current protection rules)

### Risk Assessment

| Risk                        | Likelihood | Impact | Mitigation                                    |
| --------------------------- | ---------- | ------ | --------------------------------------------- |
| Breaking existing workflows | High       | Medium | Phased rollout, disable enforcement initially |
| Team confusion              | Medium     | Low    | Training session + documentation              |
| Open PRs blocked            | Medium     | High   | Grandfather existing PRs, apply to new only   |
| Label conflicts             | Low        | Low    | Audit + rename conflicting labels             |

---

## Migration Strategy

### Option 1: Big Bang (Recommended for Small Teams)

**Timeline:** 1-2 days  
**Best For:** Teams with < 10 active Issues/PRs

1. Pick a quiet day (Friday afternoon, post-sprint)
2. Clean up all open PRs (merge or close)
3. Install enforcement workflow
4. Configure branch protection
5. Train team on new workflow
6. Resume work Monday with new process

### Option 2: Phased Rollout (Recommended for Large Teams)

**Timeline:** 2-4 weeks  
**Best For:** Teams with > 10 active Issues/PRs, distributed teams

**Phase 1 (Week 1): Documentation Only**

- Install Rule 13 documentation
- Share with team, gather feedback
- No enforcement enabled

**Phase 2 (Week 2): Soft Launch**

- Install enforcement workflow (warning mode only)
- Convert violations to warnings, not failures
- Monitor adoption, address friction

**Phase 3 (Week 3): Hard Enforcement**

- Enable blocking checks
- Grandfather existing PRs (whitelist)
- Apply strictly to new Issues/PRs only

**Phase 4 (Week 4): Full Migration**

- Clean up grandfathered PRs
- Remove whitelist
- Full enforcement active

---

## Migration Steps (Detailed)

### Step 1: Audit Current Labels

**Export existing labels:**

```bash
gh label list --json name,color,description > labels-backup.json
```

**Check for conflicts with Rule 13 labels:**

```bash
# Required labels (Rule 13):
# type:idea, type:epic, type:story, type:task
# state:idea, state:approved, state:ready, state:in-progress, state:in-review, state:done, state:released
# state:blocked, state:on-hold, state:rejected

# Check if any existing labels conflict
grep -E "^(type|state):" labels-backup.json
```

**Resolution:**

- If conflicts exist → Rename old labels (e.g., `state:review` → `old-state:review`)
- If no conflicts → Proceed

**Create Rule 13 labels:**

```bash
# See 20-rules/12-label-taxonomy.md for full list
gh label create "type:idea" --description "Idea work item" --color "fbca04"
gh label create "type:story" --description "Story work item" --color "1d76db"
# ... (create all labels from Rule 12)
```

---

### Step 2: Clean Up Open PRs

**Audit open PRs:**

```bash
gh pr list --state open --json number,title,body,author
```

**For each PR, check:**

1. Does it link to an Issue? (`Closes #<id>`)
2. Does it link to multiple Issues?
3. Is the linked Issue still valid?

**Resolution:**

- **No link:** Add `Closes #<issue>` or close PR
- **Multiple links:** Split PR or pick primary Issue
- **Invalid link:** Update to correct Issue

---

### Step 3: Backfill Issue Labels

**Find Issues without type labels:**

```bash
gh issue list --state all --json number,labels --jq '.[] | select(.labels | map(.name) | any(startswith("type:")) | not) | .number'
```

**Resolution:**

- Review each Issue, assign appropriate `type:*` label
- Assign `state:*` label based on current status

**Bulk labeling script example:**

```bash
# Label all open Issues without state as state:in-progress
gh issue list --state open --json number,labels --jq '.[] | select(.labels | map(.name) | any(startswith("state:")) | not) | .number' | while read issue; do
  gh issue edit $issue --add-label "state:in-progress"
done
```

---

### Step 4: Install Enforcement Workflow (Soft Mode)

**Copy workflow with warnings only:**

```yaml
# .github/workflows/github-workflow.yml
# Add this at the top to make errors non-blocking initially:

jobs:
  enforce-issue-labels:
    # ... existing job config
    continue-on-error: true # ADD THIS LINE (temporary)

  auto-transition-on-pr-open:
    continue-on-error: true # ADD THIS LINE (temporary)

  # ... repeat for all jobs
```

**Commit and push:**

```bash
git add .github/workflows/github-workflow.yml
git commit -m "chore: Install Rule 13 enforcement (soft mode)"
git push
```

**Monitor for 1 week:**

- Check workflow runs for failures
- Address common violations
- Update team on needed changes

---

### Step 5: Update Branch Protection

**Document current protection rules:**

```bash
# GitHub CLI doesn't expose branch protection directly, use UI
# Go to Settings → Branches → main → View rules
# Screenshot or note current settings
```

**Update to Rule 13 requirements:**

**For `main` branch:**

- Required approvals: `2` (Reviewer + CODEOWNER)
- Require review from Code Owners: ✅
- Dismiss stale approvals: ✅
- Require status checks: ✅ (include `GitHub: Workflow Integration`)

**For `develop` branch:**

- Required approvals: `1`
- Require status checks: ✅

**Breaking change alert:**
If currently allowing merge commits, this changes to squash-only.

---

### Step 6: Create/Update CODEOWNERS

**Audit current owners (if file exists):**

```bash
cat .github/CODEOWNERS
```

**Update with Rule 13 structure:**

```
# Default owner for everything
* @your-codeowner-username

# Documentation
/docs/ @tech-writer

# Backend
/src/api/ @backend-lead

# Infrastructure (security-sensitive)
/.github/ @devops @codeowner
/deploy/ @devops
/infra/ @devops

# Security (security-sensitive)
/security/ @security-lead
/auth/ @security-lead
```

---

### Step 7: Configure GitHub Project

**Option A: Migrate existing Project**

1. Add new columns: Backlog, Ready, In Progress, In Review, Done, Released, Blocked
2. Map labels to columns (Settings → Manage automation)
3. Manually move cards to correct columns
4. Archive old columns

**Option B: Create new Project**

1. Create new Project "Sprint Board (Rule 13)"
2. Set up columns per Rule 13
3. Add all open Issues to new board
4. Archive old Project

---

### Step 8: Team Training

**Schedule 1-hour session:**

**Agenda:**

1. **Why the change?** (5 min) - Explain Rule 13 benefits
2. **New workflow walkthrough** (20 min) - Demo full lifecycle
3. **Role-specific changes** (20 min) - What changes for each role
4. **Q&A** (15 min)

**Training materials:**

- Share: `20-rules/13-github-workflow.md`
- Share: `90-guides/03-operating-manual.md` (role-specific workflows)
- Demo: Create Issue → Approve → Assign → PR → Merge

---

### Step 9: Enable Hard Enforcement

**Remove `continue-on-error` from workflow:**

```yaml
# .github/workflows/github-workflow.yml
# Remove these lines:
continue-on-error: true # DELETE THIS
```

**Set PR merge queue (optional but recommended):**

- Settings → General → Pull Requests
- ✅ Always suggest updating pull request branches
- ✅ Automatically delete head branches

---

### Step 10: Monitor & Iterate

**Week 1-2 post-migration:**

- Monitor workflow failures
- Address team questions
- Refine CODEOWNERS based on routing effectiveness

**Success Metrics:**

- 100% Issues have `type:*` + `state:*` labels
- 100% PRs link to exactly one Issue
- Average cycle time (Ready → Done) decreases by 20%
- Blocker visibility improves (tracked via `state:blocked`)

---

## Breaking Changes & Impact

### 1. Squash Merge Only ⚠️

**Before:** Merge commits or rebase allowed  
**After:** Squash merge enforced

**Impact:**

- Git history becomes linear
- Individual commit messages lost (only PR title preserved)
- Commit count in Git != contribution count

**Mitigation:**

- Update Git training docs
- Ensure PR titles are descriptive
- Use PR description for detailed change log

---

### 2. 1:1 PR-Issue Linking ⚠️

**Before:** PRs could address multiple Issues or none  
**After:** Exactly one `Closes #<id>` required

**Impact:**

- Can't batch fixes in one PR
- Hotfixes need Issue created first

**Mitigation:**

- Split work into smaller Issues
- Create "Chore" Issues for multi-fix PRs
- Use `epic:*` labels to group related work

---

### 3. Auto-State Transitions ⚠️

**Before:** Manual label changes  
**After:** PR events trigger state changes

**Impact:**

- Less manual work (good!)
- Must understand trigger logic
- Can't manually override without workflow edit

**Mitigation:**

- Train team on automation rules
- Document override process for exceptions
- Monitor automation for false transitions

---

### 4. Required Reviewers ⚠️

**Before:** Any team member could review  
**After:** Role-based routing enforced

**Impact:**

- PRs may wait longer for specific reviewer
- Smaller bus factor (specific people required)

**Mitigation:**

- Assign backup reviewers in CODEOWNERS
- Use teams instead of individuals where possible
- Document SLA for review turnaround

---

## Rollback Plan

If migration causes critical issues:

### Emergency Rollback (< 1 hour)

```bash
# 1. Disable enforcement workflow
mv .github/workflows/github-workflow.yml .github/workflows/github-workflow.yml.bak
git add .github/workflows/
git commit -m "chore: Rollback Rule 13 enforcement"
git push

# 2. Revert branch protection
# Via GitHub UI: Settings → Branches → main → Edit
# Restore original settings (from Step 5 backup)

# 3. Notify team
echo "Rule 13 enforcement disabled. Reverting to previous workflow."
```

### Post-Rollback Analysis

- Document what broke
- Identify root cause (training? tooling? rule issue?)
- Plan fixes
- Schedule re-migration

---

## Common Migration Issues

### Issue: PRs failing validation, team blocked

**Symptom:** All new PRs fail with "must link to Issue"

**Fix:**

```bash
# Quick fix: Create Issues retroactively
gh issue create --title "PR #123: <description>" --label "type:task,state:in-progress"
# Update PR body with "Closes #<new-issue>"
```

### Issue: Auto-transitions happening incorrectly

**Symptom:** Issues moving to `in-review` when they shouldn't

**Fix:**

```yaml
# Edit workflow condition to be more strict
if: |
  github.event_name == 'pull_request' && 
  github.event.action == 'opened' &&
  github.event.pull_request.draft == false  # ADD THIS
```

### Issue: Too many required reviewers, PRs stuck

**Symptom:** PRs waiting days for specific person

**Fix:**

```
# Update CODEOWNERS to use teams instead of individuals
* @team-leads
/src/ @backend-team
```

---

## Success Checklist

Migration is complete when:

- [ ] All Issues have `type:*` + `state:*` labels
- [ ] All open PRs link to exactly one Issue
- [ ] Enforcement workflow running without errors
- [ ] Branch protection configured per Rule 13
- [ ] CODEOWNERS file created/updated
- [ ] GitHub Project mapped to states
- [ ] Team trained on new workflow
- [ ] Zero open questions from team
- [ ] Workflow running for 2 weeks without issues

---

## Need Help?

- **Rule 13 Reference:** `20-rules/13-github-workflow.md`
- **Enforcement Source:** `70-enforcement/18-github-workflow.yml`
- **Framework Issues:** https://github.com/nsin08/space_framework/issues

---

**Last Updated:** 2026-01-29  
**Related:** Rule 13, Rule 01, Rule 12
