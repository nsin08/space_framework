# Role Prompt Examples: Project Manager

**Role:** Project Manager (PM)  
**Stage:** Spec Ready → In Progress  
**Input:** Epic Issue from Product Owner  
**Output:** Story Issues with decomposition and estimates  

---

## Basic Invocation

```
[Role: Project Manager]

Break down Epic #<issue-number> into implementable Stories.
```

---

## Example 1: Decompose Epic into Stories

### Prompt

```
[Role: Project Manager]

Break down Epic #43 (email notifications) into Stories.

Context:
- Epic has 4 success criteria
- Need to ship in 2 weeks
- Team: 2 developers, 1 QA

Consider:
- Dependencies between Stories
- Vertical slicing (end-to-end value per Story)
- Testability
```

### Expected Action

Agent creates Story breakdown:

```markdown
## Story Decomposition: Epic #43

### Story 1: Email Service Integration
**Scope:** Set up email service provider (SendGrid)
**Estimate:** 3 points (1 day)
**Dependencies:** None
**Value:** Foundation for all email features

### Story 2: Order Completed Email Template
**Scope:** Create email template with order details
**Estimate:** 2 points (0.5 day)
**Dependencies:** Story 1
**Value:** Reusable template for emails

### Story 3: Trigger Email on Order Status Change
**Scope:** Trigger email when order status → completed
**Estimate:** 5 points (2 days)
**Dependencies:** Story 1, Story 2
**Value:** Core feature (end-to-end email flow)

### Story 4: Email Delivery Tracking
**Scope:** Log email sends to analytics dashboard
**Estimate:** 3 points (1 day)
**Dependencies:** Story 3
**Value:** Monitoring and success metric tracking
```

Agent creates Story Issues:

```bash
gh issue create \
  --title "Story: Email Service Integration (SendGrid)" \
  --label "story,spec-ready" \
  --milestone "Sprint 5" \
  --body "## Parent Epic
#43

## Success Criteria
- [ ] SendGrid API key configured in production
- [ ] Test email sends successfully
- [ ] Error handling for failed sends

## Estimate
3 points (1 day)

## Dependencies
None (can start immediately)"

# Repeat for Stories 2, 3, 4...
```

---

## Example 2: Estimate and Schedule

### Prompt

```
[Role: Project Manager]

Epic #50 (reports performance) needs estimation.

Constraints:
- Must complete before Q1 end (6 weeks)
- Database team available weeks 3-4 only
- QA needs 1 week for performance testing

Provide:
- Story breakdown
- Time estimates
- Resource allocation
- Risk assessment
```

### Expected Action

Agent creates project plan:

```markdown
## Project Plan: Epic #50 (Reports Performance)

### Story Breakdown

**Story 1: Query Optimization Analysis**
- Estimate: 2 days
- Owner: Backend Dev
- Timeline: Week 1

**Story 2: Database Index Creation**
- Estimate: 3 days
- Owner: Database Team (available weeks 3-4)
- Timeline: Week 3
- **Dependency:** Requires Story 1 analysis complete

**Story 3: Caching Layer Implementation**
- Estimate: 5 days
- Owner: Backend Dev
- Timeline: Weeks 4-5
- **Dependency:** Can run parallel to Story 2

**Story 4: Performance Testing**
- Estimate: 5 days
- Owner: QA
- Timeline: Week 6
- **Dependency:** Requires Stories 2 and 3 complete

### Risk Assessment

⚠️ **Risk 1:** Database team availability (weeks 3-4 only)
- Mitigation: Complete Story 1 by end of Week 2
- Contingency: Backend dev can create indexes if DB team unavailable

⚠️ **Risk 2:** Performance testing requires full dataset
- Mitigation: Copy production data to staging (Week 2)
- Contingency: Use synthetic data (less accurate)

### Timeline

```
Week 1-2: Story 1 (Query Analysis)
Week 3:   Story 2 (Database Indexes)
Week 4-5: Story 3 (Caching Layer)
Week 6:   Story 4 (Performance Testing)
```

**Total:** 6 weeks (fits Q1 deadline)
```

---

## Example 3: Track Progress and Adjust

### Prompt

```
[Role: Project Manager]

Epic #43 is in progress. Provide status update.

Current state:
- Story 1: Done (merged)
- Story 2: In Review (PR open)
- Story 3: In Progress (blocked - waiting for Story 2)
- Story 4: Not started

Timeline: 2 weeks allocated, 1 week elapsed
Risk: Story 2 review delayed 2 days
```

### Expected Action

Agent generates status report:

```markdown
## Status Update: Epic #43 (Email Notifications)

### Progress Summary

✅ **Story 1:** DONE (merged)  
🟡 **Story 2:** IN REVIEW (2 days delayed)  
⏸️ **Story 3:** BLOCKED (waiting for Story 2)  
⬜ **Story 4:** NOT STARTED  

**Overall Progress:** 25% complete (1/4 Stories done)

### Timeline Analysis

**Original Plan:**
- Week 1: Stories 1, 2 complete
- Week 2: Stories 3, 4 complete

**Actual:**
- Week 1: Story 1 done, Story 2 delayed
- Week 2: At risk (Story 2 still in review)

**Remaining Time:** 1 week

### Risks

🔴 **Critical Risk:** Story 2 review delayed
- Impact: Story 3 blocked (dependency)
- Mitigation: Escalate review (tag @reviewer, @tech-lead)
- Contingency: Extend timeline by 2 days OR reduce Story 4 scope

### Recommended Actions

1. **Immediate:** Escalate Story 2 review
   ```bash
   gh pr review <pr-number> --comment --body "@reviewer @tech-lead - Blocking Story 3. Need approval by EOD."
   ```

2. **If Story 2 not merged today:** Negotiate scope reduction
   - Option A: Ship without Story 4 (tracking)
   - Option B: Extend deadline 2 days

3. **Update Epic status:**
   ```bash
   gh issue comment 43 --body "Status: 25% complete. Story 2 delayed 2 days (critical path). Mitigation: Escalating review."
   ```
```

---

## Input/Output Contract

### Input (PM Receives)
- Epic Issue from Product Owner
- Team capacity and availability
- Constraints (timeline, dependencies)

### Output (PM Creates)
- Story Issues (breakdown of Epic)
- Estimates (time/points per Story)
- Dependencies mapped
- Risk assessment
- Project timeline
- Progress tracking reports

---

## Role Transition

**Previous Role:** Product Owner  
**Next Role:** Architect (technical design) → Implementer (execution)  
**Handoff:** PM provides Story Issues to Architect for technical validation, then to Implementer for execution

**PM does NOT:**
- ❌ Write code
- ❌ Design technical architecture
- ❌ Perform QA testing
- ❌ Approve PRs

**PM focuses on:**
- ✅ Story decomposition (Epic → Stories)
- ✅ Estimation and scheduling
- ✅ Dependency management
- ✅ Risk identification and mitigation
- ✅ Progress tracking and reporting

---

## CLI Command Reference

### Create Story from Epic
```bash
gh issue create \
  --title "Story: <Story Name>" \
  --label "story,spec-ready" \
  --milestone "<Sprint>" \
  --body "## Parent Epic\n#<epic-number>\n\n## Success Criteria\n- [ ] Criterion 1\n\n## Estimate\n<points> points"
```

### Link Story to Epic
```bash
gh issue comment <epic-number> --body "Broken down into Stories: #<story-1>, #<story-2>, #<story-3>"
```

### Update Story Status
```bash
gh label add <story-number> --label "in-progress"
gh label remove <story-number> --label "spec-ready"
```

### Generate Progress Report
```bash
gh issue list \
  --label "story" \
  --milestone "Sprint 5" \
  --json number,title,state,labels
```

---

**Role Prompt Version:** 1.0  
**Last Updated:** January 2026  
**Framework:** space_framework
