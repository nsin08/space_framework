# Quick Start: I'm a Reviewer

**Role:** Code Reviewer / QA

---

## Your Mission

You validate code quality and criteria satisfaction. You ensure nothing bad merges.

## Quick Actions

### Review a Pull Request

1. Read the linked Story criteria
2. Validate evidence mapping
3. Run tests locally
4. Review code quality
5. Check documentation
6. Approve or request changes

### Validate Evidence Mapping

For each row in evidence table:

```markdown
| Criterion | Test | Location | Status |
|-----------|------|----------|--------|
| Returns 200 | test_success | tests/auth.py:45 | ✅ |
```

1. ✅ Does test exist at that location?
2. ✅ Does test actually verify the criterion?
3. ✅ Does test pass?

### Run Tests Locally

```bash
# Checkout the branch
git fetch origin
git checkout <branch-name>

# Run specific tests
pytest tests/auth.py -v

# Run full suite (check regressions)
pytest
```

### Provide Feedback

**Good feedback is:**
- Specific (file, line, what's wrong)
- Actionable (how to fix)
- Referenced to criteria (why it matters)

```markdown
❌ Bad: "This doesn't look right"

✅ Good: "Line 45: Returns 201 but criterion #2 
        specifies 200. Update to match Story #42."
```

## Review Checklist

### Code Quality
- [ ] Logic correct for each criterion
- [ ] Error handling appropriate
- [ ] No hardcoded secrets
- [ ] Input validation present
- [ ] Follows conventions
- [ ] No debug statements

### Tests
- [ ] Each criterion has test
- [ ] Tests actually verify criterion
- [ ] Tests pass locally
- [ ] No regression in existing tests

### Documentation
- [ ] README updated if needed
- [ ] API docs updated if needed
- [ ] Comments for complex logic

## Your Checkpoints

| When | Your Action |
|------|-------------|
| Review requested | Start within 4 hours |
| Evidence incomplete | Request changes |
| Tests missing | Request changes |
| All good | Approve |
| Approved | CODEOWNER merges |

## You CANNOT

- Merge PRs (CODEOWNER only)
- Skip evidence validation
- Approve without running tests

---

**Navigation:** [Quick Start Index](00-index.md) | [↑ Framework Home](../README.md)
