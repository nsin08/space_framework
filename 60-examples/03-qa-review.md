# Example: QA Review Process

**Purpose:** Shows how a Reviewer validates a PR.

---

## Reviewer Workflow

### Step 1: Understand the Story

```markdown
✅ Read Story #103 acceptance criteria
✅ Understand what should be tested
✅ Note edge cases from Story
```

### Step 2: Validate Evidence Mapping

```markdown
Reviewing PR #111 evidence table:

| Criterion | Test | Exists? | Passes? |
|-----------|------|---------|--------|
| Accepts email + password | test_login_accepts_credentials | ✅ | ✅ |
| Returns 200 + token | test_login_success_returns_token | ✅ | ✅ |
| Returns 401 invalid email | test_login_unknown_email_401 | ✅ | ✅ |
| Returns 401 invalid password | test_login_wrong_password_401 | ✅ | ✅ |
| Token has user_id | test_login_token_has_user_id | ✅ | ✅ |
| Token has role | test_login_token_has_role | ✅ | ✅ |
| Token expires 24h | test_login_token_expiry_24h | ✅ | ✅ |

Result: All criteria have corresponding tests ✅
```

### Step 3: Run Tests Locally

```bash
# Clone and checkout
git fetch origin
git checkout feature/103-jwt-login

# Run tests
pytest tests/auth/test_login.py -v

# Result:
# tests/auth/test_login.py::TestLogin::test_login_accepts_credentials PASSED
# tests/auth/test_login.py::TestLogin::test_login_success_returns_token PASSED
# tests/auth/test_login.py::TestLogin::test_login_unknown_email_401 PASSED
# tests/auth/test_login.py::TestLogin::test_login_wrong_password_401 PASSED
# tests/auth/test_login.py::TestLogin::test_login_token_has_user_id PASSED
# tests/auth/test_login.py::TestLogin::test_login_token_has_role PASSED
# tests/auth/test_login.py::TestLogin::test_login_token_expiry_24h PASSED
# 
# 7 passed in 0.45s
```

### Step 4: Check for Regressions

```bash
# Run full test suite
pytest

# Result:
# 163 passed in 12.34s
# (was 156, added 7 new)
```

### Step 5: Review Code Quality

```markdown
**Code Review Checklist:**

- [x] Logic correct for each criterion
- [x] Error handling appropriate
- [x] No hardcoded secrets
- [x] Input validation present
- [x] Follows project conventions
- [x] No debug statements
- [x] Comments where needed
```

### Step 6: Check Edge Cases

```markdown
**Edge Cases Tested:**

- [x] Empty email/password
- [x] SQL injection attempt
- [x] Very long password
- [x] Unicode in email
- [ ] Rate limiting (out of scope - Story #109)
```

### Step 7: Verify Documentation

```markdown
- [x] README auth section added
- [x] API.md login endpoint documented
- [x] Example request/response included
```

---

## Review Feedback Examples

### ✅ Approval Comment

```markdown
## ✅ Approved

### Evidence Validation
All 7 acceptance criteria verified:
- Tests exist and pass locally
- Tests match criteria exactly
- Evidence mapping accurate

### Code Quality
- Clean implementation
- Good error handling
- Proper input validation

### Documentation
- README updated ✅
- API docs complete ✅

### Tests
- 7 new tests, all passing
- No regressions (163 total pass)

**Ready for CODEOWNER merge.**
```

### ❌ Request Changes Comment

```markdown
## ❌ Changes Requested

### Issue 1: Missing Edge Case
**Location:** tests/auth/test_login.py
**Problem:** No test for empty password
**Criterion:** #4 says "Returns 401 on invalid password" - empty is invalid
**Fix:** Add `test_login_empty_password_401`

### Issue 2: Evidence Mismatch
**Location:** PR description, row 3
**Problem:** Test name in evidence is `test_login_unknown_email` but actual is `test_login_unknown_email_401`
**Fix:** Update evidence table to match actual test name

### Issue 3: Documentation Gap
**Location:** API.md
**Problem:** Error response format not documented
**Fix:** Add example 401 response body

---

Please address these issues and re-request review.
```

---

## DoD Checklist Completed

```markdown
# Definition of Done Checklist

**Story:** #103
**PR:** #111
**Reviewer:** @sarah-reviewer
**Date:** 2024-01-15

## ✅ Code Quality
| Check | Status |
|-------|--------|
| All acceptance criteria met | ✅ |
| Evidence mapping complete | ✅ |
| Tests added | ✅ (7 new) |
| All tests passing | ✅ (163 total) |
| No regressions | ✅ |

## ✅ Documentation
| Check | Status |
|-------|--------|
| README updated | ✅ |
| API docs updated | ✅ |

## ✅ Process
| Check | Status |
|-------|--------|
| PR linked to Story | ✅ |
| CI/CD passing | ✅ |

**Reviewer Sign-off:** @sarah-reviewer ✅
**Ready for CODEOWNER merge.**
```

---

**Navigation:** [Examples Index](00-index.md) | [↑ Framework Home](../README.md)
