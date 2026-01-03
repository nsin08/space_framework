# Rule 08: PR Hygiene

**Purpose:** Maintain clean, reviewable PRs. Prevent noise.

**Enforcement:** PR Template + GitHub Actions

---

## Summary

PRs must be atomic, well-documented, and linked. Messy PRs are BLOCKED.

## PR Requirements

### 1. Single Concern

Each PR addresses ONE Story.

```
✅ Good: "Add JWT login endpoint" (1 story)
❌ Bad: "Add login + password reset + OAuth" (3 stories)
```

### 2. Linked to Story

Must include `Closes #<story-id>`.

```markdown
Closes #42
```

### 3. Template Complete

ALL sections of PR template filled. No TODOs or placeholders.

### 4. Evidence Mapped

Each acceptance criterion mapped to test.

### 5. Reasonable Size

| Metric | Target | Limit |
|--------|--------|-------|
| Files changed | < 10 | Max 25 |
| Lines added | < 300 | Max 800 |
| Lines removed | < 200 | Max 500 |

## PR Template

```markdown
## Description

<!-- What does this PR do? -->

Closes #<issue-number>

## Changes

<!-- List specific changes -->

- 
- 
- 

## Evidence Mapping

| Criterion | Test | Location | Status |
|-----------|------|----------|--------|
| | | | |

## Checklist

- [ ] All acceptance criteria met with evidence
- [ ] Tests added and passing
- [ ] No regressions (existing tests pass)
- [ ] Documentation updated
- [ ] PR linked to story (`Closes #`)
- [ ] Branch up to date with main

## Screenshots (if UI change)

<!-- Add before/after screenshots -->

## Notes for Reviewers

<!-- Anything reviewers should know? -->
```

## What Gets Blocked

| Issue | Block Reason |
|-------|-------------|
| No issue link | Cannot trace to requirement |
| Template incomplete | Missing required info |
| Evidence missing | Cannot verify criteria |
| Failing tests | Quality gate |
| Merge conflicts | Branch not ready |
| TODOs in template | Incomplete documentation |

## Review Guidelines

### For Reviewers

1. **Check evidence first** - Does test match criterion?
2. **Run locally** - Don't just skim code
3. **Verify edge cases** - Are negative paths tested?
4. **Check docs** - Updated where needed?
5. **Actionable feedback** - Be specific, not vague

### Feedback Format

```
❌ Bad: "This doesn't look right"
✅ Good: "Line 45: Expected 200 but test checks for 201 per criterion #3"
```

## Commit Guidelines

### Message Format

```
<type>(<scope>): <subject>

<body>

Closes #<issue>
```

### Examples

```
feat(auth): add JWT login endpoint

- Add POST /api/auth/login
- Add token generation
- Add input validation

Closes #42
```

```
fix(auth): handle null password gracefully

- Add null check before bcrypt compare
- Return 400 instead of 500 for null input

Closes #99
```

---

**Rule ID:** 08-PR-HYGIENE  
**Severity:** MANDATORY  
**Navigation:** [Rules Index](00-index.md) | [↑ Framework Home](../README.md)
