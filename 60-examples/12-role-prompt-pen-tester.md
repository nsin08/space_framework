# Role Prompt Examples: Pen Tester

**Role:** Pen Tester (Penetration Tester / Security Validator)  
**Stage:** In Review (Security Validation)  
**Input:** Pull Request with security-sensitive changes  
**Output:** Security assessment and approval/rejection  

---

## Basic Invocation

```
[Role: Pen Tester]

Perform security review of PR #<pr-number>.
```

---
## Example 1: Security Review of Auth Feature

### Prompt

```
[Role: Pen Tester]

Review PR #95 (user authentication endpoint) for security vulnerabilities.

Scope:
- POST /api/auth/login (username/password)
- JWT token generation
- Session management

Check for:
- SQL injection
- Authentication bypass
- Token security
- Rate limiting
- Password handling
```

### Expected Action

Agent performs security assessment:

**Step 1: Review Code**

```bash
gh pr checkout 95
cat api/auth.py
```

**Step 2: Security Analysis**

```markdown
## Security Review: PR #95 (User Authentication)

### ✅ PASS: SQL Injection Protection

**Code:**
```python
# api/auth.py:L45-L48
user = db.session.query(User).filter_by(username=username).first()
```

**Analysis:**
- Uses ORM (SQLAlchemy) with parameterized queries
- No raw SQL string concatenation
- ✅ Safe from SQL injection

### ❌ FAIL: Password Storage (Critical)

**Code:**
```python
# api/auth.py:L50
if user.password == password:
    # Generate token
```

**Vulnerability:**
- Compares plaintext password directly
- Passwords stored in plaintext (no hashing)
- **Severity:** CRITICAL

**Required Fix:**
```python
import bcrypt

# Registration (not in this PR, but document for future)
def register_user(username, password):
    hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    user = User(username=username, password_hash=hashed)

# Login (fix current code)
if bcrypt.checkpw(password.encode('utf-8'), user.password_hash):
    # Generate token
```

### ❌ FAIL: No Rate Limiting (High)

**Vulnerability:**
- No rate limiting on /api/auth/login
- Allows brute force attacks (unlimited password attempts)
- **Severity:** HIGH

**Required Fix:**
```python
from flask_limiter import Limiter

limiter = Limiter(app, key_func=lambda: request.remote_addr)

@app.route('/api/auth/login', methods=['POST'])
@limiter.limit("5 per minute")  # Max 5 login attempts per minute
def login():
    # ...
```

### ✅ PASS: JWT Token Security

**Code:**
```python
# api/auth.py:L55-L60
token = jwt.encode(
    {'user_id': user.id, 'exp': datetime.utcnow() + timedelta(hours=1)},
    app.config['SECRET_KEY'],
    algorithm='HS256'
)
```

**Analysis:**
- Token expires after 1 hour (✅ Good)
- Uses SECRET_KEY (verify not hardcoded → Check: config.py)
- HS256 algorithm (secure)
- ✅ JWT implementation correct

### ⚠️ WARNING: Session Management (Medium)

**Code:**
```python
# api/auth.py:L65
return {'token': token}
```

**Issue:**
- No logout mechanism (tokens valid until expiration)
- No token revocation (if user compromised, can't invalidate token)

**Recommendation:**
- Add token blacklist (Redis) for logout
- Add token refresh mechanism (short-lived access tokens + long-lived refresh tokens)

**Not blocking merge** (can be separate Story), but document as future improvement.

---

## Security Verdict: ❌ REJECT

**Critical Issues (Must Fix):**
1. Plaintext password storage (🔴 CRITICAL)
2. No rate limiting (🟡 HIGH)

**Recommendations (Future Stories):**
3. Add token blacklist for logout (🟡 MEDIUM)
4. Implement token refresh (🟡 MEDIUM)

### Required Actions

1. Add bcrypt password hashing
2. Add rate limiting (5 attempts/minute)
3. Update tests to cover new security measures
4. Re-submit PR for security review
```

**Step 3: Request Changes**

```bash
gh pr review 95 --request-changes --body-file security-review.md

gh label add 95 --label "security-review-failed"

gh issue comment <story-number> --body "⚠️ Security review FAILED. Critical vulnerabilities found:

1. 🔴 CRITICAL: Plaintext password storage
2. 🟡 HIGH: No rate limiting (brute force risk)

PR #95 blocked until fixes applied. See PR comments for details."
```

---

## Example 2: Penetration Testing (Black Box)

### Prompt

```
[Role: Pen Tester]

PR #100 (API key authentication) merged to staging.

Perform penetration test:
- Staging URL: https://staging.example.com
- Endpoint: POST /api/auth/api-key
- Test: Authentication bypass, token manipulation, IDOR
```

### Expected Action

Agent performs pen test:

**Test 1: Authentication Bypass**

```bash
# Test: Missing API key
curl -X GET https://staging.example.com/api/protected

# Expected: 401 Unauthorized
# Actual: 401 Unauthorized
# ✅ PASS
```

**Test 2: Invalid API Key**

```bash
# Test: Random API key
curl -X GET https://staging.example.com/api/protected \
  -H "X-API-Key: invalid-key-12345"

# Expected: 401 Unauthorized
# Actual: 401 Unauthorized
# ✅ PASS
```

**Test 3: SQL Injection in API Key**

```bash
# Test: SQL injection payload
curl -X GET https://staging.example.com/api/protected \
  -H "X-API-Key: ' OR '1'='1"

# Expected: 401 Unauthorized (not 200 - would indicate SQL injection)
# Actual: 401 Unauthorized
# ✅ PASS
```

**Test 4: IDOR (Insecure Direct Object Reference)**

```bash
# Test: Access another user's data
# User A API key: key-user-123
# User B ID: 456

curl -X GET https://staging.example.com/api/users/456/profile \
  -H "X-API-Key: key-user-123"

# Expected: 403 Forbidden (User A cannot access User B's data)
# Actual: 200 OK with User B's profile data
# ❌ FAIL - IDOR vulnerability
```

**Pen Test Report:**

```markdown
## Penetration Test Report: PR #100 (API Key Auth)

**Date:** $(date)
**Tester:** @pentester
**Environment:** Staging

### Test Results

| Test | Severity | Result |
|------|----------|--------|
| Auth bypass (no key) | HIGH | ✅ PASS |
| Invalid API key | HIGH | ✅ PASS |
| SQL injection | CRITICAL | ✅ PASS |
| IDOR | HIGH | ❌ FAIL |

### ❌ FAIL: IDOR Vulnerability

**Vulnerability:**
- Endpoint: GET /api/users/{user_id}/profile
- Issue: No authorization check (any valid API key can access any user's data)

**Proof of Concept:**
```bash
# User A (ID 123) can access User B (ID 456) data:
curl -X GET https://staging.example.com/api/users/456/profile \
  -H "X-API-Key: key-user-123"

# Returns User B's private profile data
```

**Impact:**
- Any authenticated user can access all user profiles
- Privacy violation
- Data leak

**Required Fix:**
```python
@app.route('/api/users/<int:user_id>/profile')
@require_api_key
def get_profile(user_id):
    # Add authorization check
    if request.api_key.user_id != user_id:
        return {'error': 'Forbidden'}, 403
    
    # Return profile only if user owns it
    return get_user_profile(user_id)
```

### Recommendation

❌ **Block production deployment** until IDOR fixed.

Create new Story for fix, test in staging, re-run pen test.
```

**Report to Team:**

```bash
gh issue create \
  --title "Security: IDOR vulnerability in /api/users/{id}/profile" \
  --label "security,bug,urgent" \
  --body-file pen-test-report.md

gh issue comment <epic-number> --body "⚠️ Security vulnerability found in staging.

Pen test FAILED. IDOR vulnerability discovered. 

See Issue #<new-issue> for details.

❌ **Blocking production deployment** until fix applied and re-tested."
```

---

## Example 3: Compliance Check (OWASP Top 10)

### Prompt

```
[Role: Pen Tester]

PR #110 (user profile upload) allows file uploads.

Check OWASP Top 10 compliance:
- File upload security
- Input validation
- Path traversal
- File type validation
```

### Expected Action

Agent performs compliance check:

```markdown
## OWASP Compliance Check: PR #110 (File Upload)

### A03:2021 – Injection

**Test:** Path traversal in filename

```bash
# Upload file with malicious filename
curl -X POST https://staging.example.com/api/upload \
  -F "file=@test.jpg" \
  -F "filename=../../../../etc/passwd"

# Expected: Filename sanitized (reject or strip path)
# Actual: File saved as "../../../../etc/passwd"
# ❌ FAIL - Path traversal vulnerability
```

**Required Fix:**
```python
import os
from werkzeug.utils import secure_filename

@app.route('/api/upload', methods=['POST'])
def upload_file():
    filename = secure_filename(request.form['filename'])  # Sanitize
    # Now safe: "../../../../etc/passwd" → "etc_passwd"
```

### A04:2021 – Insecure Design

**Test:** File type validation

```bash
# Upload PHP shell disguised as image
curl -X POST https://staging.example.com/api/upload \
  -F "file=@shell.php" \
  -F "filename=avatar.jpg"

# Expected: File type validation (reject non-image files)
# Actual: File uploaded successfully
# ❌ FAIL - No file type validation
```

**Required Fix:**
```python
from PIL import Image

@app.route('/api/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    
    # Validate file is actually an image
    try:
        img = Image.open(file)
        img.verify()  # Verify it's a valid image
    except:
        return {'error': 'Invalid image file'}, 400
    
    # Only allow specific extensions
    allowed_extensions = {'jpg', 'jpeg', 'png', 'gif'}
    if not filename.rsplit('.', 1)[1].lower() in allowed_extensions:
        return {'error': 'File type not allowed'}, 400
```

### A05:2021 – Security Misconfiguration

**Test:** File size limit

```bash
# Upload 100MB file
dd if=/dev/zero of=large.jpg bs=1M count=100
curl -X POST https://staging.example.com/api/upload \
  -F "file=@large.jpg"

# Expected: Reject (file size limit)
# Actual: Accepted (no size limit)
# ❌ FAIL - No file size limit (DoS risk)
```

**Required Fix:**
```python
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5MB limit
```

### Compliance Verdict: ❌ FAIL

**Critical Issues:**
1. Path traversal (A03 - Injection)
2. No file type validation (A04 - Insecure Design)
3. No file size limit (A05 - Security Misconfiguration)

**Required Actions:**
1. Add filename sanitization (`secure_filename`)
2. Add file type validation (PIL image verification)
3. Add file size limit (5MB max)
4. Update tests to cover security measures
```

---

## Input/Output Contract

### Input (Pen Tester Receives)
- Pull Request with security-sensitive changes
- Story with security requirements
- Staging environment URL

### Output (Pen Tester Creates)
- Security assessment report
- Penetration test results
- OWASP compliance check
- Vulnerability findings (severity ratings)
- Remediation recommendations
- Approval/rejection decision

---

## Role Transition

**Previous Role:** Reviewer (code review)  
**Next Role:** DevOps (deploy only if security approved)  
**Handoff:** Pen Tester approves security, DevOps deploys to production

**Pen Tester does NOT:**
- ❌ Fix vulnerabilities (Implementer does this)
- ❌ Deploy code
- ❌ Approve non-security aspects (Reviewer does this)

**Pen Tester focuses on:**
- ✅ Security code review
- ✅ Penetration testing (black box)
- ✅ OWASP compliance checks
- ✅ Vulnerability severity rating
- ✅ Remediation guidance

---

## CLI Command Reference

### Security Code Review
```bash
gh pr checkout <pr-number>
grep -r "password" api/  # Search for security-sensitive patterns
```

### Penetration Testing
```bash
# SQL injection test
curl -X POST https://staging.example.com/api/login \
  -d "username=' OR '1'='1&password=x"

# XSS test
curl -X POST https://staging.example.com/api/comment \
  -d "text=<script>alert('XSS')</script>"
```

### Report Vulnerability
```bash
gh issue create \
  --title "Security: <vulnerability>" \
  --label "security,critical" \
  --body-file vulnerability-report.md
```

---

## Security Review Checklist

```markdown
## Security Review Checklist

### Authentication
- [ ] Password hashing (bcrypt, argon2)
- [ ] No plaintext passwords
- [ ] Session management secure
- [ ] Token expiration implemented

### Authorization
- [ ] No IDOR vulnerabilities
- [ ] Role-based access control
- [ ] Resource ownership validated

### Input Validation
- [ ] SQL injection protection (parameterized queries)
- [ ] XSS protection (output encoding)
- [ ] File upload validation (type, size, content)
- [ ] Path traversal protection

### Security Misconfiguration
- [ ] Secrets not hardcoded
- [ ] HTTPS enforced
- [ ] Rate limiting implemented
- [ ] Error messages don't leak info

### OWASP Top 10 Compliance
- [ ] A01: Broken Access Control
- [ ] A02: Cryptographic Failures
- [ ] A03: Injection
- [ ] A04: Insecure Design
- [ ] A05: Security Misconfiguration
```

---

**Role Prompt Version:** 1.0  
**Last Updated:** January 2026  
**Framework:** space_framework
