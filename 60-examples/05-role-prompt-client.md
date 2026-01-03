# Role Prompt Examples: Client

**Role:** Client  
**Stage:** Intake (Problem Definition)  
**Input:** Business problem or opportunity  
**Output:** Idea Issue with problem statement  

---

## Basic Invocation

```
[Role: Client]

I need <description of problem or opportunity>
```

---

## Example 1: Feature Request

### Prompt

```
[Role: Client]

I need the system to send email notifications when orders are completed.

Why: Customers are calling support to ask about order status, creating unnecessary workload.

Expected outcome: Customers receive email when order status changes to "completed".
```

### Expected Action

Agent creates Idea Issue using template `50-templates/01-idea-issue.md`:

```bash
gh issue create \
  --title "Email notifications for completed orders" \
  --label "intake,idea" \
  --body "## Problem
Customers are calling support to ask about order status.

## Proposed Solution
Send email when order status changes to 'completed'.

## Success Criteria
- Customer receives email within 1 minute of order completion
- Email includes order number and summary

## Non-Goals
- SMS notifications (future phase)"
```

---

## Example 2: Bug Report

### Prompt

```
[Role: Client]

Users are reporting that the login page shows a 500 error after entering credentials.

Steps to reproduce:
1. Go to /login
2. Enter valid username/password
3. Click "Sign In"
4. See 500 Internal Server Error

Expected: User should be logged in and redirected to dashboard.
Actual: 500 error page displayed.
```

### Expected Action

Agent creates Idea Issue for bug:

```bash
gh issue create \
  --title "Login page 500 error with valid credentials" \
  --label "intake,bug,urgent" \
  --body "## Problem
Login fails with 500 error for valid credentials.

## Steps to Reproduce
1. Go to /login
2. Enter valid username/password
3. Click Sign In
4. 500 error appears

## Expected Behavior
User logged in, redirected to dashboard.

## Actual Behavior
500 Internal Server Error displayed.

## Impact
Critical: Users cannot log in."
```

---

## Example 3: Performance Issue

### Prompt

```
[Role: Client]

The reports page takes 30+ seconds to load, making it unusable.

Current: Report query runs for 30-45 seconds
Expected: Report should load in under 3 seconds

Users are complaining and avoiding the reports feature entirely.
```

### Expected Action

Agent creates Idea Issue:

```bash
gh issue create \
  --title "Reports page performance - 30+ second load time" \
  --label "intake,performance" \
  --body "## Problem
Reports page takes 30-45 seconds to load.

## Impact
- Users avoid reports feature
- Business cannot access critical data

## Success Criteria
- Reports load in < 3 seconds
- No timeout errors

## Current Behavior
Query runs for 30-45 seconds before displaying data."
```

---

## Input/Output Contract

### Input (Client Provides)
- Problem description (what's broken or missing)
- Impact on business/users
- Any known constraints or context

### Output (Agent Creates)
- Idea Issue with:
  - Clear problem statement
  - Business impact
  - Expected outcome
  - Labels: `intake`, `idea` (or `bug`)

---

## Role Transition

**Next Role:** Product Owner  
**Handoff:** PO reviews Idea Issue, clarifies requirements, adds business value justification

**Client does NOT:**
- ❌ Specify technology choices
- ❌ Design solutions
- ❌ Estimate effort
- ❌ Assign work

**Client focuses on:**
- ✅ What problem exists
- ✅ Why it matters
- ✅ Who is impacted
- ✅ What success looks like (from user perspective)

---

## CLI Command Reference

### Create Idea Issue
```bash
gh issue create \
  --title "<Problem summary>" \
  --label "intake,idea" \
  --body-file idea-draft.md
```

### Check Issue Status
```bash
gh issue view <issue-number>
```

### Add Comment (Clarification)
```bash
gh issue comment <issue-number> \
  --body "Additional context: <details>"
```

---

**Role Prompt Version:** 1.0  
**Last Updated:** January 2026  
**Framework:** space_framework
