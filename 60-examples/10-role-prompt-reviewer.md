# Role Prompt Examples: Reviewer

**Role:** Reviewer  
**Stage:** In Review (Quality Assurance)  
**Input:** Pull Request from Implementer  
**Output:** Review approval/rejection with feedback  

---

## Basic Invocation

```
[Role: Reviewer]

Review PR #<pr-number>.
```

---

## Example 1: Review PR with Evidence Validation

### Prompt

```
[Role: Reviewer]

Review PR #75 (email service integration).

Story #51 success criteria:
- [ ] AWS SES configured
- [ ] Test email sends successfully
- [ ] Error handling for failed sends

Validate:
- All criteria met with evidence
- Tests passing
- Documentation updated
- No unrelated changes
```

### Expected Action

Agent performs PR review:

**Step 1: Fetch PR and Story**
```bash
gh pr view 75
gh issue view 51
```

**Step 2: Review Evidence Mapping**

```markdown
## Review: PR #75 (Email Service Integration)

### Criterion 1: AWS SES configured

✅ **PASS**
- Evidence: `EmailService.__init__()` initializes `boto3.client('ses')`
- Code: `services/email_service.py:L8-L10`
- Validated: SES client properly initialized

### Criterion 2: Test email sends successfully

✅ **PASS**
- Evidence: `test_send_email_success` PASSING
- Test file: `tests/test_email_service.py:L12-L23`
- Validated: Test mocks SES, verifies send_email called with correct params

### Criterion 3: Error handling for failed sends

✅ **PASS**
- Evidence: 3 test cases covering error scenarios
  - `test_send_email_transient_error_retries` (L25-L40)
  - `test_send_email_permanent_error_no_retry` (L42-L55)
  - `test_send_email_max_retries_exceeded` (L57-L70)
- Validated: Transient errors retry, permanent errors don't retry
```

**Step 3: Check Tests Locally**

```bash
gh pr checkout 75
pytest tests/test_email_service.py -v

# Output:
# tests/test_email_service.py::test_send_email_success PASSED
# tests/test_email_service.py::test_send_email_transient_error_retries PASSED
# tests/test_email_service.py::test_send_email_permanent_error_no_retry PASSED
# tests/test_email_service.py::test_send_email_max_retries_exceeded PASSED
# 4 passed in 0.15s
```

**Step 4: Verify Documentation**

```bash
cat README.md | grep -A 10 "Email Service"

# Output shows:
# ## Email Service
# ### Configuration
# ### Usage
# ### Error Handling
```

✅ **Documentation updated**

**Step 5: Check for Unrelated Changes**

```bash
gh pr diff 75 --name-only

# Output:
# services/email_service.py
# tests/test_email_service.py
# README.md
```

✅ **No unrelated changes** (only files related to Story #51)

**Step 6: Approve PR**

```bash
gh pr review 75 --approve --body "## Review Approval

✅ **All success criteria met with evidence**

### Validation Results

1. AWS SES configured: ✅ PASS (services/email_service.py:L8-L10)
2. Test email sends: ✅ PASS (test_send_email_success PASSING)
3. Error handling: ✅ PASS (3 test cases covering transient/permanent errors)

### Tests
- ✅ All 4 tests passing locally
- ✅ CI passing

### Documentation
- ✅ README updated with configuration and usage

### Code Quality
- ✅ No unrelated changes
- ✅ Follows project conventions
- ✅ Clear error handling

**Approved for merge.**"
```

---

## Example 2: Request Changes (Incomplete Evidence)

### Prompt

```
[Role: Reviewer]

Review PR #80 (reports performance - indexing).

Story #60 success criteria:
- [ ] Reports query < 10 seconds
- [ ] Indexes added to reports table
- [ ] Query plan shows index usage

PR claims 8-second query time, but I don't see benchmarks in PR description.
```

### Expected Action

Agent requests changes:

```bash
gh pr review 80 --request-changes --body "## Review: Changes Requested

### Issue: Incomplete Evidence for Criterion 1

**Criterion:** Reports query < 10 seconds  
**Claimed:** 8.2 seconds  
**Problem:** No benchmark evidence provided in PR description

#### Required:
1. Add BEFORE/AFTER query timing to PR description
2. Include test dataset size (number of rows)
3. Show EXPLAIN ANALYZE output demonstrating index usage

#### Example Format:

\`\`\`
## Performance Benchmarks

**Test Dataset:** 10,000 rows

**Before (no indexes):**
EXPLAIN ANALYZE SELECT ...
Execution Time: 32.5 seconds

**After (with indexes):**
EXPLAIN ANALYZE SELECT ...
Execution Time: 8.2 seconds

**Improvement:** 73% faster
\`\`\`

### Other Criteria: OK

✅ Criterion 2: Indexes added (migrations/005_add_reports_indexes.sql)
✅ Criterion 3: Query plan provided (shows idx_reports_user)

### Action Required

Update PR description with complete benchmark evidence, then request re-review."
```

---

## Example 3: Review with Architecture Concerns

### Prompt

```
[Role: Reviewer]

Review PR #85 (user profile photo upload).

Story #55 criteria met, BUT:
- PR uploads files to /tmp on backend (not S3)
- Architecture notes specified direct S3 upload
- Implementer deviated from design

How should I handle this?
```

### Expected Action

Agent flags architecture deviation:

```bash
gh pr review 85 --request-changes --body "## Review: Architecture Deviation

### Issue: Implementation Does Not Match Architecture

**Architecture (Story #55 comments):**
> Files should upload directly to S3 via pre-signed URLs (no backend file handling)

**Current Implementation:**
- Files uploaded to `/tmp` on backend
- Backend then uploads to S3
- This violates architecture decision

#### Problems with Current Approach:

1. **Scalability:** Backend becomes bottleneck (file uploads block request threads)
2. **Storage:** `/tmp` fills up on backend (disk space issue)
3. **Cost:** EC2 bandwidth more expensive than direct S3 upload

#### Required Changes:

1. Remove backend file handling (`/tmp` uploads)
2. Implement pre-signed URL pattern:

\`\`\`python
# Backend generates pre-signed URL
@app.route('/api/profile/photo/upload-url', methods=['POST'])
def get_upload_url():
    s3 = boto3.client('s3')
    url = s3.generate_presigned_url(
        'put_object',
        Params={'Bucket': 'profiles', 'Key': f'photos/{user_id}.jpg'},
        ExpiresIn=300
    )
    return {'upload_url': url}

# Frontend uploads directly to S3
fetch(upload_url, {
    method: 'PUT',
    body: file,
    headers: {'Content-Type': 'image/jpeg'}
})
\`\`\`

3. Update tests to mock S3 pre-signed URL generation

### Next Steps

1. Consult with @architect on correct implementation pattern
2. Refactor to use pre-signed URLs
3. Update PR with architecture-compliant solution

**Blocking merge until architecture alignment.**"

gh issue comment 55 --body "@architect @implementer PR #85 deviates from architecture (uses /tmp instead of pre-signed URLs). Please align implementation with design notes."
```

---

## Input/Output Contract

### Input (Reviewer Receives)
- Pull Request from Implementer
- Story with success criteria
- Architecture notes
- Test results (CI)

### Output (Reviewer Creates)
- Review approval (if all criteria met)
- OR review comments requesting changes
- Feedback on:
  - Evidence completeness
  - Test coverage
  - Documentation quality
  - Architecture alignment
  - Code quality

---

## Role Transition

**Previous Role:** Implementer  
**Next Role:** DevOps (merge and deploy)  
**Handoff:** Reviewer approves PR, DevOps merges and deploys

**Reviewer does NOT:**
- ❌ Merge PRs (DevOps does this)
- ❌ Rewrite code (request changes instead)
- ❌ Approve PRs without validating evidence

**Reviewer focuses on:**
- ✅ Validating all success criteria met
- ✅ Verifying test coverage
- ✅ Checking documentation updated
- ✅ Ensuring architecture alignment
- ✅ Confirming no unrelated changes

---

## CLI Command Reference

### Fetch and Review PR
```bash
gh pr view <pr-number>
gh pr diff <pr-number>
gh pr checks <pr-number>
```

### Checkout PR Locally
```bash
gh pr checkout <pr-number>
pytest tests/  # Run tests
```

### Approve PR
```bash
gh pr review <pr-number> --approve --body "<approval message>"
```

### Request Changes
```bash
gh pr review <pr-number> --request-changes --body "<feedback>"
```

### Add Review Comment (No Approval/Rejection)
```bash
gh pr review <pr-number> --comment --body "<comment>"
```

---

## Review Checklist

Use this for every PR review:

```markdown
## PR Review Checklist

### Success Criteria
- [ ] All criteria from Story mapped to evidence
- [ ] Evidence is concrete (file:line references, test names)
- [ ] No missing criteria

### Tests
- [ ] Tests added for all criteria
- [ ] Tests passing locally
- [ ] CI passing
- [ ] Test coverage adequate

### Documentation
- [ ] README updated (if user-facing feature)
- [ ] API docs updated (if API changes)
- [ ] Code comments clear

### Code Quality
- [ ] No unrelated changes
- [ ] Follows project conventions
- [ ] Architecture notes followed
- [ ] Error handling present

### Security (if applicable)
- [ ] Input validation present
- [ ] No SQL injection risks
- [ ] No XSS vulnerabilities
- [ ] Secrets not hardcoded
```

---

**Role Prompt Version:** 1.0  
**Last Updated:** January 2026  
**Framework:** space_framework
