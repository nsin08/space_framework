# Example: Epic Breakdown

**Purpose:** Shows how to break an Idea into Epic and Stories.

---

## Original Idea (#100)

```markdown
# 💡 Idea: User Authentication System

## Business Problem
Users cannot access protected resources. We need secure authentication.

## Success Criteria
1. Users can register with email/password
2. Users can login and receive auth token
3. Protected endpoints reject unauthenticated requests
```

---

## Epic (#101)

```markdown
# 🎯 Epic: User Authentication System

Parent: #100

## Overview
Implement complete authentication flow including registration, login, and token validation.

## Architecture Notes

### Components Affected
- API Gateway (new auth middleware)
- User Service (new service)
- Database (new users table)

### Technical Approach
- JWT tokens for stateless auth
- bcrypt for password hashing
- PostgreSQL for user storage

### Dependencies
- Database setup (#98 - DONE)
- JWT library selection (jsonwebtoken)

## Stories
- [ ] #102 - User registration endpoint
- [ ] #103 - User login endpoint  
- [ ] #104 - Auth middleware
- [ ] #105 - Password reset flow

## Non-Goals
- OAuth/social login (future Epic)
- MFA (future Epic)
- Session management (using stateless JWT)
```

---

## Story (#102) - Registration

```markdown
# 📖 Story: User Registration Endpoint

Parent: #101

## Description
Create POST /api/auth/register endpoint for new user registration.

## Acceptance Criteria
1. [ ] POST /api/auth/register accepts email + password
2. [ ] Returns 201 with user object (no password) on success
3. [ ] Returns 400 if email already exists
4. [ ] Returns 400 if password < 8 characters
5. [ ] Password stored as bcrypt hash
6. [ ] Email stored lowercase and trimmed

## Success Criteria
| Criterion | Test Approach |
|-----------|---------------|
| Returns 201 on success | test_register_success |
| Returns 400 on duplicate | test_register_duplicate_email |
| Password validation | test_register_short_password |

## Non-Goals
- Email verification (Story #106)
- Welcome email (Story #107)

## Technical Notes
- Use bcrypt with cost factor 12
- Validate email format with regex
- Return sanitized user object (no password hash)

## Estimate
3 story points (~2 days)
```

---

## Story (#103) - Login

```markdown
# 📖 Story: User Login Endpoint

Parent: #101

## Description
Create POST /api/auth/login endpoint for user authentication.

## Acceptance Criteria
1. [ ] POST /api/auth/login accepts email + password
2. [ ] Returns 200 with JWT token on success
3. [ ] Returns 401 on invalid email
4. [ ] Returns 401 on invalid password
5. [ ] Token contains user_id and role claims
6. [ ] Token expires after 24 hours

## Success Criteria
| Criterion | Test Approach |
|-----------|---------------|
| Returns token on success | test_login_success |
| Returns 401 on bad password | test_login_invalid_password |
| Token has correct claims | test_login_token_claims |
| Token expires correctly | test_login_token_expiry |

## Non-Goals
- Refresh tokens (Story #108)
- Rate limiting (Story #109)

## Estimate
3 story points (~2 days)
```

---

## Traceability Chain

```
Idea #100 (Auth System)
    └──► Epic #101 (Auth Epic)
            ├──► Story #102 (Registration) → PR #110 → v1.2.0
            ├──► Story #103 (Login) → PR #111 → v1.2.0
            ├──► Story #104 (Middleware) → PR #112 → v1.2.0
            └──► Story #105 (Password Reset) → PR #115 → v1.3.0
```

---

**Navigation:** [Examples Index](00-index.md) | [↑ Framework Home](../README.md)
