# Rule 02: Definition of Ready (DoR)

**Purpose:** Entry gate for implementation. Work CANNOT start until satisfied.

**Enforcement:** GitHub Actions (70-enforcement/01-enforce-state-machine.yml)

---

## Summary

No work starts until the Definition of Ready is 100% satisfied. This prevents wasted effort on unclear requirements.

## The Checklist (ENFORCED)

### Required for ALL Issues

| # | Criterion | Validation |
|---|-----------|------------|
| 1 | **Clear title** | Describes WHAT, not HOW |
| 2 | **Problem statement** | WHY this work matters |
| 3 | **Acceptance criteria** | Specific, measurable, testable |
| 4 | **Success criteria** | How we know it's done |
| 5 | **Scope boundaries** | What's NOT included (non-goals) |
| 6 | **Owner assigned** | Who is responsible |

### Required for Stories

| # | Criterion | Validation |
|---|-----------|------------|
| 7 | **Parent Epic linked** | `Parent: #<epic-id>` in body |
| 8 | **Estimated effort** | Story points or time |
| 9 | **Dependencies identified** | Blockers listed |
| 10 | **Test approach defined** | How criteria will be verified |

### Required for Epics

| # | Criterion | Validation |
|---|-----------|------------|
| 11 | **Business value stated** | ROI or strategic alignment |
| 12 | **Architecture notes** | Technical approach documented |
| 13 | **Stakeholder approval** | Client/PO approved |

## Examples

### ❌ NOT Ready (Vague)

```markdown
## Title: Add authentication

## Description
We need to add user authentication.

## Acceptance Criteria
- Users can log in
```

**Why it fails:**
- No success criteria (how do we know it works?)
- No scope boundaries (OAuth? SAML? MFA?)
- No test approach
- No parent Epic

### ✅ Ready (Specific)

```markdown
## Title: Implement JWT login endpoint

Parent: #42

## Problem Statement
Users cannot access protected resources because there is no authentication.

## Acceptance Criteria
1. POST /api/auth/login accepts email + password
2. Returns JWT token on success (200)
3. Returns 401 on invalid credentials
4. Token expires after 24 hours
5. Token includes user_id and role claims

## Success Criteria
- All acceptance criteria verified by tests
- Response time < 200ms at p95
- No secrets logged

## Non-Goals (Out of Scope)
- Password reset (separate story)
- OAuth/social login (future Epic)
- MFA (future Epic)

## Dependencies
- User table exists (#38 - DONE)
- JWT library selected (jsonwebtoken)

## Test Approach
- Unit tests for token generation
- Integration tests for endpoint
- Security tests for validation

## Estimate
3 story points (~2 days)
```

## Enforcement

See: `70-enforcement/01-enforce-state-machine.yml`

When label `state:ready` is added:
1. Automation checks required fields
2. If any missing, label is removed
3. Comment added listing missing criteria
4. Issue stays in current state

## Transition

```
┌─────────────┐      DoR Met       ┌─────────────┐
│   BACKLOG   │ ─────────────────► │    READY    │
└─────────────┘                    └─────────────┘
      │                                   │
      │ DoR NOT met                       │ Assigned
      ▼                                   ▼
┌─────────────┐                    ┌─────────────┐
│   BLOCKED   │                    │ IN PROGRESS │
└─────────────┘                    └─────────────┘
```

---

**Rule ID:** 02-DEFINITION-OF-READY  
**Severity:** MANDATORY  
**Navigation:** [Rules Index](00-index.md) | [↑ Framework Home](../README.md)
