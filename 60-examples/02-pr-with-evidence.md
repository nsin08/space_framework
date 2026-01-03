# Example: PR with Evidence Mapping

**Purpose:** Shows how to properly map acceptance criteria to test evidence.

---

## The Story (#103)

```markdown
## Acceptance Criteria
1. [ ] POST /api/auth/login accepts email + password
2. [ ] Returns 200 with JWT token on success
3. [ ] Returns 401 on invalid email
4. [ ] Returns 401 on invalid password
5. [ ] Token contains user_id and role claims
6. [ ] Token expires after 24 hours
```

---

## The PR (#111)

```markdown
## Description

Implements JWT login endpoint per Story #103.

Closes #103

## Changes

- Added POST /api/auth/login endpoint
- Added JWT token generation with configurable expiry
- Added input validation for email/password
- Added comprehensive error handling

## Evidence Mapping

| Criterion | Test | Location | Status |
|-----------|------|----------|--------|
| Accepts email + password | test_login_accepts_credentials | tests/auth/test_login.py:25 | ✅ |
| Returns 200 + token on success | test_login_success_returns_token | tests/auth/test_login.py:32 | ✅ |
| Returns 401 on invalid email | test_login_unknown_email_401 | tests/auth/test_login.py:48 | ✅ |
| Returns 401 on invalid password | test_login_wrong_password_401 | tests/auth/test_login.py:55 | ✅ |
| Token has user_id claim | test_login_token_has_user_id | tests/auth/test_login.py:62 | ✅ |
| Token has role claim | test_login_token_has_role | tests/auth/test_login.py:70 | ✅ |
| Token expires in 24h | test_login_token_expiry_24h | tests/auth/test_login.py:78 | ✅ |

## Checklist

### Code Quality
- [x] All acceptance criteria met with evidence above
- [x] Tests added and passing (7 new tests)
- [x] No regressions (all 156 existing tests pass)
- [x] Code follows project conventions
- [x] No debug statements

### Documentation
- [x] README updated (auth section added)
- [x] API docs updated (login endpoint)
- [x] Code comments for JWT generation logic

### Process
- [x] PR linked to story (`Closes #103`)
- [x] Branch: `feature/103-jwt-login`
- [x] Branch up to date with main
- [x] Self-reviewed the diff

## Notes for Reviewers

Focus areas:
1. JWT secret handling (line 45-52)
2. Token expiry logic (line 78-85)
3. Error message consistency (lines 90-105)
```

---

## Test File Reference

```python
# tests/auth/test_login.py

import pytest
from datetime import datetime, timedelta

class TestLogin:
    
    def test_login_accepts_credentials(self, client):
        """Criterion 1: Accepts email + password"""
        response = client.post('/api/auth/login', json={
            'email': 'test@example.com',
            'password': 'validpassword123'
        })
        assert response.status_code in [200, 401]  # Accepts the input
    
    def test_login_success_returns_token(self, client, registered_user):
        """Criterion 2: Returns 200 + token on success"""
        response = client.post('/api/auth/login', json={
            'email': registered_user.email,
            'password': 'validpassword123'
        })
        assert response.status_code == 200
        assert 'token' in response.json()
    
    def test_login_unknown_email_401(self, client):
        """Criterion 3: Returns 401 on invalid email"""
        response = client.post('/api/auth/login', json={
            'email': 'nonexistent@example.com',
            'password': 'anypassword'
        })
        assert response.status_code == 401
    
    def test_login_wrong_password_401(self, client, registered_user):
        """Criterion 4: Returns 401 on invalid password"""
        response = client.post('/api/auth/login', json={
            'email': registered_user.email,
            'password': 'wrongpassword'
        })
        assert response.status_code == 401
    
    def test_login_token_has_user_id(self, client, registered_user):
        """Criterion 5a: Token contains user_id"""
        response = client.post('/api/auth/login', json={
            'email': registered_user.email,
            'password': 'validpassword123'
        })
        token = response.json()['token']
        claims = decode_token(token)
        assert 'user_id' in claims
        assert claims['user_id'] == registered_user.id
    
    def test_login_token_has_role(self, client, registered_user):
        """Criterion 5b: Token contains role"""
        response = client.post('/api/auth/login', json={
            'email': registered_user.email,
            'password': 'validpassword123'
        })
        token = response.json()['token']
        claims = decode_token(token)
        assert 'role' in claims
    
    def test_login_token_expiry_24h(self, client, registered_user):
        """Criterion 6: Token expires after 24 hours"""
        response = client.post('/api/auth/login', json={
            'email': registered_user.email,
            'password': 'validpassword123'
        })
        token = response.json()['token']
        claims = decode_token(token)
        
        exp = datetime.fromtimestamp(claims['exp'])
        expected = datetime.utcnow() + timedelta(hours=24)
        
        # Allow 5 minute tolerance
        assert abs((exp - expected).total_seconds()) < 300
```

---

## Why This Works

1. **1:1 Mapping** - Each criterion has exactly one test
2. **Location** - Exact file and line for verification
3. **Status** - Clear pass/fail
4. **Reproducible** - Anyone can run and verify

---

**Navigation:** [Examples Index](00-index.md) | [↑ Framework Home](../README.md)
