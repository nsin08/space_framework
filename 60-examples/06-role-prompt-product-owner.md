# Role Prompt Examples: Product Owner

**Role:** Product Owner (PO)  
**Stage:** Intake → Spec Ready  
**Input:** Idea Issue from Client  
**Output:** Epic Issue with business value and success criteria  

---

## Basic Invocation

```
[Role: Product Owner]

Review Idea Issue #<issue-number> and convert to Epic with business value and measurable success criteria.
```

---

## Example 1: Convert Idea to Epic

### Prompt

```
[Role: Product Owner]

Review Idea Issue #42 (email notifications) and create Epic.

Business context:
- Support receives 200 status calls/week (costs $2000/week)
- Expected ROI: 80% reduction in status calls
- Priority: High (customer satisfaction + cost reduction)
```

### Expected Action

Agent creates Epic Issue:

```bash
gh issue create \
  --title "Epic: Email Notifications for Order Status" \
  --label "epic,spec-ready" \
  --body "## Business Value

**Problem:** Customers call support for order status (200 calls/week).

**Value:** 
- Reduce support calls by 80% (save $1600/week)
- Improve customer satisfaction (proactive updates)
- Reduce support workload

**ROI:** $83K annual savings (vs $20K implementation)

## Success Criteria

- [ ] Email sent within 1 minute of order status change
- [ ] Email includes: order number, status, summary, tracking link
- [ ] 95% delivery rate (measured via email service)
- [ ] Support calls re: status reduced by 80% within 30 days

## Non-Goals

- SMS notifications (future phase)
- In-app notifications (separate Epic)
- Historical order emails (only new orders)

## Acceptance Criteria

1. When order status changes to 'completed'
   - THEN customer receives email within 1 minute
2. Email includes all required fields
   - AND email is readable on mobile + desktop
3. Email delivery tracked in analytics dashboard

## Parent Issue
Idea: #42"

gh issue comment 42 --body "Converted to Epic #43"
gh issue close 42 --reason "converted to Epic #43"
```

---

## Example 2: Prioritize and Validate

### Prompt

```
[Role: Product Owner]

Epic #50 (reports performance) is requested. Validate business priority.

Context:
- 200 active users
- 50 use reports weekly
- Alternative: Export to Excel (workaround exists)

Is this Epic worth prioritizing over:
- Epic #48 (new payment gateway) - revenue impact
- Epic #49 (security audit fixes) - compliance requirement
```

### Expected Action

Agent performs prioritization analysis:

```markdown
## Prioritization Analysis: Epic #50 (Reports Performance)

**Usage Data:**
- 50/200 users (25%) use reports
- Workaround exists (Excel export)

**Business Impact:**
- Medium (usability issue, not blocking)
- No revenue/compliance risk

**Comparison:**
- Epic #48 (payment gateway): HIGH - revenue impact
- Epic #49 (security audit): HIGH - compliance/legal requirement
- Epic #50 (reports perf): MEDIUM - usability improvement

**Recommendation:** Defer to Q2. Prioritize #48 and #49 first.
```

Agent comments on Epic:

```bash
gh issue comment 50 \
  --body "Prioritization: MEDIUM. Defer to Q2 (after Epics #48, #49). \
  Reason: Workaround exists, lower impact than revenue/compliance issues."

gh label add 50 --label "backlog,q2"
```

---

## Example 3: Define Non-Goals Explicitly

### Prompt

```
[Role: Product Owner]

Epic #55 (user profile page) is too broad. Define non-goals to limit scope.

Requested features:
- Profile photo upload
- Bio text
- Social media links
- Activity feed
- Privacy settings
- Account deletion

Target: MVP launchable in 2 weeks.
```

### Expected Action

Agent refines Epic with non-goals:

```bash
gh issue edit 55 --body "## Scope

**In Scope (MVP):**
- Profile photo upload (required)
- Bio text (required)
- Privacy toggle: public/private (required)

**Non-Goals (Future Phases):**
- ❌ Social media links (Phase 2)
- ❌ Activity feed (Phase 2)
- ❌ Account deletion (Phase 3 - legal review needed)

**Why Non-Goals:**
- Social media links: Low usage data from user research
- Activity feed: Complex implementation (not MVP-critical)
- Account deletion: Requires legal/compliance review (in progress)

**Success Criteria:**
- User can upload profile photo
- User can edit bio (max 500 chars)
- User can toggle profile visibility (public/private)
- All changes save successfully

**Timeline:** 2 weeks (3 Stories)"
```

---

## Input/Output Contract

### Input (PO Receives)
- Idea Issue from Client
- Business context and requirements
- Constraints (budget, timeline, resources)

### Output (PO Creates)
- Epic Issue with:
  - Business value and ROI
  - Measurable success criteria
  - Explicit non-goals
  - Acceptance criteria
  - Priority and labels

---

## Role Transition

**Previous Role:** Client  
**Next Role:** Project Manager (prioritization) + Architect (feasibility)  
**Handoff:** PM validates Epic against roadmap, Architect validates technical feasibility

**PO does NOT:**
- ❌ Design technical architecture
- ❌ Estimate implementation effort
- ❌ Write Stories (that's PM + Tech Lead)
- ❌ Assign developers

**PO focuses on:**
- ✅ Business value and ROI
- ✅ Measurable success criteria
- ✅ Scope boundaries (non-goals)
- ✅ Priority relative to other work

---

## CLI Command Reference

### Create Epic from Idea
```bash
gh issue create \
  --title "Epic: <Feature Name>" \
  --label "epic,spec-ready" \
  --body-file epic-draft.md
```

### Link Epic to Idea
```bash
gh issue comment <idea-number> --body "Converted to Epic #<epic-number>"
gh issue close <idea-number> --reason "converted to Epic"
```

### Add Business Value
```bash
gh issue edit <epic-number> --body-file updated-epic.md
```

### Prioritize Epic
```bash
gh label add <epic-number> --label "priority-high"
gh issue edit <epic-number> --add-project "Q1 Roadmap"
```

---

**Role Prompt Version:** 1.0  
**Last Updated:** January 2026  
**Framework:** space_framework
