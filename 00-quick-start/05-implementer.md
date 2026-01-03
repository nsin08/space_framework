# Quick Start: I'm an Implementer

**Role:** Developer / Individual Contributor (IC)

---

## Your Mission

You build features and fix bugs. You write code, tests, and docs.

## Quick Actions

### Start Work on a Story

1. Get assigned a Story with `state:ready`
2. Read acceptance criteria carefully
3. Create branch:
   ```bash
   git checkout -b feature/<story-id>-<slug>
   # Example: feature/42-jwt-login
   ```
4. Story moves to `state:in-progress`

### Implement the Feature

1. Write code for acceptance criteria
2. Write tests for each criterion
3. Update documentation
4. Self-review your changes

### Open Pull Request

1. Push your branch
2. Create PR using template
3. Fill evidence mapping:

```markdown
| Criterion | Test | Location | Status |
|-----------|------|----------|--------|
| Returns 200 on success | test_login_success | tests/auth.py:45 | ✅ |
```

4. Link to Story: `Closes #42`
5. Request review

## The Golden Rules

| DO | DON'T |
|----|-------|
| Implement what's in criteria | Add unrequested features |
| Write tests for each criterion | Skip tests |
| Update docs | Leave docs stale |
| Self-review before PR | Rush to open PR |
| Respond to feedback quickly | Ignore review comments |

## Branch Naming

```
<type>/<issue-id>-<slug>

Examples:
  feature/42-jwt-login
  fix/99-null-pointer
  docs/55-api-readme
```

## Evidence Mapping Template

```markdown
| Criterion | Test | Location | Status |
|-----------|------|----------|--------|
| | | | ✅/❌ |
```

## Your Checkpoints

| When | Your Action |
|------|-------------|
| Assigned Story | Read criteria, create branch |
| Coding | Implement only what's specified |
| Tests written | Each criterion has test |
| PR opened | Fill evidence mapping |
| Review feedback | Address promptly |
| Approved | Wait for CODEOWNER merge |

## You CANNOT

- Merge your own PR (CODEOWNER only)
- Approve your own PR
- Skip workflow states
- Implement features not in criteria

---

**Navigation:** [Quick Start Index](00-index.md) | [↑ Framework Home](../README.md)
