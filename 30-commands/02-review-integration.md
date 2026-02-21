# /review Command Specification: Framework Integration

**Version**: 1.0  
**Date**: January 22, 2026  
**Related**: [Reviewer Role](../10-roles/06-reviewer.md), [PR Hygiene Rule](../20-rules/08-pr-hygiene.md), [Definition of Done](../20-rules/03-definition-of-done.md)

---

## Overview

The `/review` command automates and enforces the space_framework review workflow defined in Rule 08 (PR Hygiene) and the Reviewer role guide.

---

## 1. /review Command (Phase 2)

### Purpose
Request an automated code review against Definition of Done + Evidence Mapping requirements.

### Syntax
```
/review                                    (request default review)
/review --type code                        (code quality focused)
/review --type architecture                (design focused)
/review --type security                    (security focused)
/review --type dod                         (DoD compliance focused)
/review --copilot                          (request GitHub Copilot review)
/review --blockers-only                    (only flagged issues, not suggestions)
```

### Parameters
- `--type` (optional): Review focus type
  - `code` (default): Code quality, maintainability, bugs
  - `architecture`: Design patterns, system design, dependencies
  - `security`: Vulnerabilities, secrets, input validation
  - `dod`: Definition of Done compliance
  - `all`: All of the above

- `--copilot` (optional): Request automated GitHub Copilot review (Phase 2+)
- `--blockers-only` (optional): Only report blocking issues, not suggestions

### Authorized Roles
- Implementer (on own PR) ✅
- Author (on own PR) ✅
- PM ✅
- Reviewer (on assigned PR) ⚠️
- CodeOwner ✅

### Prerequisites
- Issue must be in "In Progress" state
- PR must exist and be linked to issue
- PR must follow PR Hygiene rules (linked story, template complete)
- CI must be passing (or show warning if failing)

### Validation

The `/review` command validates:

1. **PR Hygiene** (from Rule 08):
   - ✅ PR has linked story (`Closes #<issue>`)
   - ✅ PR template complete (no TODOs or placeholders)
   - ✅ PR is single-concern (one story, not multiple)
   - ✅ PR size reasonable (< 10 files, < 300 lines added)
   - ✅ Branch is up-to-date with main

2. **Evidence Mapping** (from Rule 08 + Definition of Done):
   - ✅ Evidence Mapping table has entries
   - ✅ Each acceptance criterion mapped to test
   - ✅ Test location is specified (file path + line)
   - ✅ Status column filled (✅ or 🟡 or ❌)

3. **CI Status**:
   - ✅ Tests passing
   - 🟡 Some failures (show warning but proceed)
   - ❌ Critical failures (block review)

4. **Code Review** (Reviewer role checklist):
   - Correctness (criteria → test mapping)
   - Quality (readability, maintainability)
   - Security (secrets, vulnerabilities)
   - Documentation (README, API docs, comments)

### Effects

1. **Post Checklist Comment**:
   ```
   ## Code Review Checklist

   ### PR Hygiene ✅
   - [x] Linked to story (#42)
   - [x] Template complete
   - [x] Single concern
   - [x] Size reasonable
   - [x] Up-to-date with main

   ### Evidence Mapping ✅
   - [x] Acceptance criteria mapped
   - [x] Test locations specified
   - [x] All criteria have evidence

   ### CI Status ✅
   - [x] Tests passing
   - [x] No regressions

   ### Code Review (Automated)
   - [x] Correctness: Criteria → Tests verified
   - [x] Quality: Code readable & maintainable
   - [x] Security: No hardcoded secrets
   - [x] Documentation: README updated

   ### Ready for Human Review ✅
   Code is ready for Reviewer approval.
   ```

2. **Request Human Review**:
   - Auto-assign Reviewer from CODEOWNERS
   - Tag in comment: `@reviewer, this PR is ready for your review`

3. **Update Issue State** (if configured):
   - Move to "In Review" column on project board
   - Add label: `status:in-review` (if not present)

4. **Audit Trail**:
   - Log command execution
   - Log validation results
   - Log which reviewer was assigned

### Error Cases

#### Error 1: PR Not Linked
```
❌ Validation Failed: /review

Issue: PR not linked to story

Current: No linked issue
Required: PR must include "Closes #<issue-number>"

Fix:
1. Edit PR description
2. Add: Closes #42 (replace 42 with your story number)
3. Save
4. Run: /review again
```

#### Error 2: Template Incomplete
```
❌ Validation Failed: /review

Issue: PR template incomplete

Missing sections:
- [ ] Description
- [ ] Evidence Mapping table

Fix:
1. Edit PR description
2. Complete all template sections (no TODOs or placeholders)
3. Save
4. Run: /review again
```

#### Error 3: Evidence Mapping Missing
```
❌ Validation Failed: /review

Issue: Evidence Mapping incomplete

Problems:
- Criterion 1: No test location specified
- Criterion 2: Status column empty (use ✅ or ❌)

Fix:
1. Edit PR description
2. Fill Evidence Mapping table:
   | Criterion | Test | Location | Status |
   |-----------|------|----------|--------|
   | Criterion 1 | test_login_valid() | src/test/auth.py:45 | ✅ |
3. Save
4. Run: /review again
```

#### Error 4: Tests Failing
```
⚠️ Warning: /review proceeding (but CI status is concerning)

Status:
- [x] PR Hygiene: Valid
- [x] Evidence Mapping: Complete
- ❌ Tests: 3 failing

Issues:
- test_login_timeout: timeout in 1000ms
- test_oauth_flow: missing mock credential
- test_logout: state not cleared

Recommendation:
Fix tests before requesting human review.

Options:
1. Push fixes & run: /review again
2. Continue with human review anyway (at risk)
```

#### Error 5: PR Too Large
```
❌ Validation Failed: /review

Issue: PR exceeds reasonable size

Metrics:
- Files changed: 23 (limit: 10)
- Lines added: 450 (limit: 300)

Recommendation:
Split into smaller PRs:
- PR 1: Login endpoint
- PR 2: Password validation
- PR 3: Error handling

See Rule 08 (PR Hygiene) for details.
```

### Success Response

```
✅ Review Complete: /review

All validations passed ✅

### PR Hygiene ✅
- Linked to story #42
- Template complete
- Single concern (Add JWT login)
- Size: 8 files, 245 lines added
- Up-to-date with main

### Evidence Mapping ✅
- 5 acceptance criteria
- All mapped to tests
- All test locations specified
- Test status: ✅ all passing

### Code Review ✅
**Correctness**: All criteria → test evidence verified
**Quality**: Code is readable and maintainable
**Security**: No secrets found, input validation present
**Documentation**: README updated with API docs

---

### Ready for Human Review ✅

**Assigned Reviewer**: @bob (from CODEOWNERS)
**Expected Response**: < 1 business day

**Next Steps**:
1. @bob will review code
2. @bob will approve or request changes
3. Once approved, CodeOwner will merge

---

**Need changes before review?** Push fixes and run: /review again
```

---

## 2. Integration with Existing Workflow

### Current Reviewer Workflow (Manual)
1. Author opens PR
2. Author tags reviewers: `@bob, @charlie`
3. Reviewers read Story, note acceptance criteria
4. Reviewers check CI status
5. Reviewers verify evidence mapping (manual)
6. Reviewers read code
7. Reviewers approve or request changes (manually)

### New Workflow with /review (Automated Pre-Flight)
1. Author opens PR
2. Author types: `/review`
3. System validates PR Hygiene (linked story, template, size, etc.)
4. System validates Evidence Mapping (criteria → tests → locations)
5. System validates CI (tests passing)
6. System auto-assigns Reviewer from CODEOWNERS
7. System posts "Ready for Human Review" comment
8. Reviewer reads comment (checklist already done)
9. Reviewer focuses on code quality & correctness (not format/hygiene)
10. Reviewer approves or requests changes (only real concerns)

**Result**: Human reviewers spend less time on hygiene checks, more time on actual code review.

---

## 3. Reviewer Role Integration

### Current Reviewer Responsibilities (from Role 06)

The Reviewer role has these steps:
1. Read linked Story (understand what should be built)
2. Note acceptance criteria (your checklist)
3. Check CI status (don't review if failing)
4. Verify evidence mapping (each criterion → test) ← **AUTOMATED BY /review**
5. Review code for correctness
6. Review code for quality (readable, maintainable)
7. Check security implications
8. Verify documentation updated
9. Provide specific, actionable feedback
10. Approve or Request Changes

### With /review Command

Steps 3-4 become automated. Reviewer workflow simplifies to:

1. **See /review checklist comment** (steps 3-4 already done)
2. **Read linked Story** (understand what should be built)
3. **Note acceptance criteria** (from /review output)
4. **Review code quality** (line-by-line code review)
5. **Check security implications**
6. **Provide feedback** (if issues found)
7. **Approve** (if all good)

**Time savings**: 30-40% less time on hygiene checks, more focus on actual code quality.

---

## 4. Error Message Pattern Alignment

The `/review` error messages align with **Reviewer Role Feedback Format**:

```
❌ BLOCKING: [PR Validation] Criterion 1: No test evidence specified

BLOCKING: PR template evidence mapping is incomplete.
- Criterion 1 "User can login with valid credentials" has no test location
- Criterion 2 "Invalid password returns 401" has status=❌ (failing)

ACTION REQUIRED:
1. Edit PR description
2. Add test locations for each criterion
3. Fix failing tests
4. Run: /review again
```

This matches the Reviewer's feedback format (BLOCKING / SUGGESTION / QUESTION).

---

## 5. Definition of Done Integration

The `/review` command enforces Definition of Done (Rule 03) by checking:

- [ ] Evidence Mapping (each criterion has test location)
- [ ] Tests passing (CI status)
- [ ] Documentation (README, API docs)
- [ ] No regressions (existing tests pass)

These are prerequisites before `/review` succeeds.

---

## 6. Architecture: Implementation Details

### How /review Works

```python
def handle_review_command(pr, issue, user, args):
    """
    1. Validate PR Hygiene
    2. Validate Evidence Mapping
    3. Validate CI Status
    4. Run Code Review checks
    5. Post checklist
    6. Assign reviewer
    """
    
    # Step 1: PR Hygiene Validation
    result = validate_pr_hygiene(pr)
    if not result.pass:
        return error("PR Hygiene validation failed", result.errors)
    
    # Step 2: Evidence Mapping Validation
    result = validate_evidence_mapping(pr, issue)
    if not result.pass:
        return error("Evidence mapping incomplete", result.errors)
    
    # Step 3: CI Status Check
    ci_status = get_ci_status(pr)
    if ci_status == "FAILED":
        return error("Tests failing", ci_status.failures)
    
    # Step 4: Code Review Checks (automated)
    code_review = run_code_review(pr)  # Lint, security scan, etc.
    
    # Step 5: Post Checklist
    checklist = create_review_checklist(result, ci_status, code_review)
    post_comment(pr, checklist)
    
    # Step 6: Auto-assign Reviewer
    reviewer = get_codeowner(pr.files)
    request_review(pr, reviewer)
    
    return success("Review request posted")
```

### Validation Functions

```python
def validate_pr_hygiene(pr):
    """Validates Rule 08: PR Hygiene"""
    checks = {
        "linked_story": has_closes_issue(pr.body),  # Closes #<issue>
        "template_complete": is_template_filled(pr.body),  # No TODOs
        "single_concern": issue_count(pr) == 1,  # One story only
        "reasonable_size": is_size_ok(pr),  # < 10 files, < 300 lines
        "up_to_date": is_up_to_date(pr),  # Rebased on main
    }
    return ValidationResult(checks)

def validate_evidence_mapping(pr, issue):
    """Validates Rule 08 + DoD: Evidence Mapping"""
    mapping = extract_evidence_table(pr.body)
    checks = {
        "all_criteria_mapped": all_criteria_in_mapping(mapping, issue),
        "test_locations_specified": all_tests_have_location(mapping),
        "status_filled": all_status_columns_filled(mapping),
        "tests_passing": all_tests_pass(mapping),
    }
    return ValidationResult(checks)

def run_code_review(pr):
    """Automated code quality checks"""
    return {
        "secrets": scan_for_secrets(pr.diff),
        "lint": run_linter(pr.diff),
        "coverage": check_test_coverage(pr.diff),
        "security": scan_for_vulnerabilities(pr.diff),
    }
```

---

## 7. Roll-Out Plan

### Phase 2A: Basic /review
- PR Hygiene validation
- Evidence Mapping validation
- Auto-assign Reviewer
- Post checklist comment

### Phase 2B: Enhanced /review
- Automated code quality checks (lint, secrets)
- Test coverage analysis
- Security vulnerability scanning

### Phase 3: AI-Enhanced /review
- GitHub Copilot code review integration
- Architecture pattern detection
- Suggestion generation

---

## 8. Success Metrics

After `/review` is implemented:

| Metric | Target |
|--------|--------|
| Time for Reviewer to review | -30% (less hygiene checks) |
| PR hygiene violations caught before human review | > 95% |
| Evidence mapping completion rate | > 90% |
| Reviewer SLA met (< 2 business days) | > 95% |

---

## 9. Related Documents

- [Reviewer Role Guide](../10-roles/06-reviewer.md) - Human reviewer responsibilities
- [Rule 08: PR Hygiene](../20-rules/08-pr-hygiene.md) - PR requirements
- [Rule 03: Definition of Done](../20-rules/03-definition-of-done.md) - DoD checklist
- [Architecture Paper](../.context/project/SLASH_COMMANDS_ARCHITECTURE.md) - System design

---

**End of Document**

*This specification integrates the /review command with existing space_framework review processes, automating hygiene checks and freeing reviewers to focus on code quality.*
