# Rule 04: Artifact Linking

**Purpose:** Maintain traceability from business idea to production code.

**Enforcement:** GitHub Actions (70-enforcement/02-enforce-artifact-linking.yml)

---

## Summary

Every line of code must trace back to a business requirement. Orphan artifacts are BLOCKED.

## The Traceability Chain

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    TRACEABILITY CHAIN                                       │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   Idea #100  ───►  Epic #101  ───►  Story #102  ───►  PR #103  ───►  Release v1.2
│       │              │               │               │                │
│       ▼              ▼               ▼               ▼                ▼
│   Business       Technical       Implementation   Code            Production
│   Need           Plan            Task             Change          Deployment
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Linking Requirements

### 1. Epic → Idea

**Format:** Include in Epic body:
```markdown
Parent: #<idea-id>
```

**Validation:** Automation checks parent exists and is type `idea`.

### 2. Story → Epic

**Format:** Include in Story body:
```markdown
Parent: #<epic-id>
```

**Validation:** Automation checks parent exists and is type `epic`.

### 3. PR → Story

**Format:** Include in PR title or body:
```markdown
Closes #<story-id>
```

**Validation:**
- Exactly ONE Story linked (not zero, not multiple)
- Story exists and is in `in-progress` state
- Merge blocked if link missing or invalid

### 4. Branch → Story

**Format:** Branch name must follow:
```
<type>/<story-id>-<slug>

Examples:
  feature/102-jwt-login
  fix/105-null-pointer
  docs/108-api-reference
```

**Validation:** Pre-commit hook rejects non-conforming names.

### 5. Release → PRs

**Format:** Auto-generated from merged PRs:
```markdown
## v1.2.0 Release Notes

### Features
- JWT login endpoint (#103) - Closes #102
- Password reset (#107) - Closes #106

### Fixes
- Null pointer fix (#109) - Closes #105
```

## Enforcement

See: `70-enforcement/02-enforce-artifact-linking.yml`

### On PR Open/Update:

```yaml
steps:
  - name: Check issue link
    script: |
      const body = context.payload.pull_request.body || '';
      const match = body.match(/[Cc]loses #(\d+)/);
      
      if (!match) {
        core.setFailed('PR must include "Closes #<story-id>"');
        return;
      }
      
      // Verify story exists and is correct type
      const storyId = match[1];
      const story = await getIssue(storyId);
      
      if (!story.labels.includes('type:story')) {
        core.setFailed(`Issue #${storyId} is not a story`);
      }
```

## Violation Handling

| Violation | System Response |
|-----------|----------------|
| PR without Story link | Merge blocked |
| PR with multiple Story links | Merge blocked |
| Story without Epic link | Warning (not blocking) |
| Epic without Idea link | Warning (not blocking) |
| Branch without Story ID | Pre-commit rejects |

## Audit Benefits

| Question | Answer From |
|----------|-------------|
| "Why does this code exist?" | Follow Story → Epic → Idea |
| "What changed in this release?" | Follow Release → PRs → Stories |
| "Is this requirement implemented?" | Follow Idea → Epic → Story → PR |
| "Who approved this change?" | PR approval history |

---

**Rule ID:** 04-ARTIFACT-LINKING  
**Severity:** MANDATORY  
**Navigation:** [Rules Index](00-index.md) | [↑ Framework Home](../README.md)
