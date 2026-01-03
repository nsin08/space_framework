# Quick Start: I'm Stuck

**Purpose:** Troubleshooting guide for common issues.

---

## Common Issues

### "I can't start work - Story not in Ready"

**Cause:** Story doesn't have `state:ready` label.

**Fix:**
1. Check if DoR checklist is complete
2. If not, work with Tech Lead to complete
3. If complete, ask PM to add `state:ready`

---

### "My PR won't merge - CI failing"

**Cause:** Tests or checks are failing.

**Fix:**
1. Click on failed check to see details
2. Fix the failing tests locally
3. Push the fix
4. Wait for CI to re-run

---

### "My PR won't merge - No CODEOWNER approval"

**Cause:** CODEOWNER hasn't approved yet.

**Fix:**
1. Ensure reviewer has approved first
2. Request CODEOWNER review
3. If blocked > 4 hours, escalate to PM

---

### "Branch name rejected"

**Cause:** Branch doesn't match pattern.

**Pattern:** `<type>/<issue-id>-<slug>`

**Fix:**
```bash
# Rename branch
git branch -m old-name feature/42-correct-name
git push origin -u feature/42-correct-name
```

---

### "PR missing issue link"

**Cause:** No `Closes #<id>` in PR body.

**Fix:**
1. Edit PR description
2. Add `Closes #<story-id>`
3. Save

---

### "Evidence mapping incomplete"

**Cause:** Not all criteria have tests mapped.

**Fix:**
1. List each acceptance criterion
2. Write test for each one
3. Add to evidence table:

```markdown
| Criterion | Test | Location | Status |
|-----------|------|----------|--------|
| Each one | test_name | file.py:line | ✅ |
```

---

### "Story stuck in In Progress"

**Cause:** No PR opened, or PR not linked.

**Fix:**
1. If no PR: Open one
2. If PR exists: Add `Closes #<story-id>`
3. Story auto-transitions to `in-review`

---

### "I need to work on something not in a Story"

**Cause:** Ad-hoc work without tracking.

**Fix:**
1. Create a Story or Task first
2. Get it to `state:ready`
3. Then start work
4. Exception: True emergency hotfix (requires 2 approvals)

---

### "Who do I ask about X?"

| Question About | Ask |
|----------------|-----|
| Requirements | Product Owner |
| Technical approach | Architect |
| Priorities | Project Manager |
| Code review | Reviewer |
| Merge | CODEOWNER |
| Deployment | DevOps |
| Security | PenTester |

---

## Still Stuck?

1. Check the relevant Quick Start guide for your role
2. Check the Rules for enforcement details
3. Check Examples for patterns
4. Ask your PM or Tech Lead

---

**Navigation:** [Quick Start Index](00-index.md) | [↑ Framework Home](../README.md)
