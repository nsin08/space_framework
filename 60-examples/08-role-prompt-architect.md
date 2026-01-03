# Role Prompt Examples: Architect

**Role:** Architect  
**Stage:** Spec Ready (Technical Design)  
**Input:** Story Issues from Project Manager  
**Output:** Technical design notes and architecture decisions  

---

## Basic Invocation

```
[Role: Architect]

Provide technical design for Story #<issue-number>.
```

---

## Example 1: Design Architecture for Story

### Prompt

```
[Role: Architect]

Design technical approach for Story #51 (email service integration).

Constraints:
- Must support 10,000 emails/day
- Budget: $100/month for email service
- Existing stack: Python/Flask, PostgreSQL, Redis
- Deployment: AWS

Provide:
- Recommended email service
- Integration pattern
- Error handling strategy
- Monitoring approach
```

### Expected Action

Agent creates architecture notes:

```markdown
## Technical Design: Story #51 (Email Service Integration)

### Architecture Decision: Email Service Selection

**Options Evaluated:**

1. **SendGrid**
   - Cost: $20/month (40K emails/month)
   - Pros: Python SDK, webhook support, analytics
   - Cons: More complex than needed for MVP

2. **AWS SES**
   - Cost: $10/month (10K emails = $1, + $0 for AWS SNS)
   - Pros: Native AWS integration, lower cost
   - Cons: More setup complexity

3. **Mailgun**
   - Cost: $35/month (50K emails/month)
   - Pros: Developer-friendly API
   - Cons: Higher cost

**Recommendation:** AWS SES
- Reason: Lowest cost, native AWS integration, meets volume requirements
- Risk: More complex than SendGrid (acceptable for cost savings)

### Integration Pattern

```python
# Architecture: Async email queue

# 1. Order service publishes event
order_service.publish_event("order.completed", order_id)

# 2. Email worker consumes event from queue (SQS)
email_worker.consume("order.completed") -> send_email(order)

# 3. Email service sends via AWS SES
ses_client.send_email(to, subject, body)

# 4. Log delivery status
analytics.log("email.sent", order_id, status)
```

**Components:**
- SQS queue (decouple order service from email sending)
- Worker service (process email queue)
- AWS SES client (send emails)
- DynamoDB table (track email delivery status)

### Error Handling

```python
# Retry strategy
try:
    ses_client.send_email(...)
except SESException as e:
    if e.is_transient():
        retry_queue.push(email_task, delay=60)  # Retry after 1 min
    else:
        dead_letter_queue.push(email_task)  # Manual review
        alert_ops("Email send failed permanently")
```

**Error Cases:**
- Transient errors (rate limit, timeout): Retry 3 times
- Permanent errors (invalid email, blacklist): Dead letter queue
- Service outage: Queue backs up (SQS retention 14 days)

### Monitoring

**Metrics to Track:**
- Email send rate (emails/minute)
- Delivery success rate (% delivered)
- Queue depth (backlog size)
- Error rate by type

**Alerts:**
- Error rate > 5% for 5 minutes
- Queue depth > 1000 (backlog)
- Delivery rate < 90%

### Implementation Notes for Developer

```python
# File: services/email_service.py

class EmailService:
    def __init__(self):
        self.ses = boto3.client('ses', region='us-east-1')
    
    def send_order_completed_email(self, order):
        """
        Send email when order is completed.
        
        Args:
            order: Order object with customer_email, order_id
        
        Returns:
            message_id: SES message ID or None if failed
        """
        # Template in templates/email/order_completed.html
        # Error handling as per architecture notes
        pass
```

### Testing Strategy

- Unit tests: Mock SES client
- Integration tests: Use SES sandbox (test email addresses)
- Load tests: Simulate 10K emails/day
```

Agent adds architecture notes to Story:

```bash
gh issue comment 51 --body-file architecture-notes.md
gh label add 51 --label "architecture-approved"
```

---

## Example 2: Technical Feasibility Review

### Prompt

```
[Role: Architect]

Review Epic #55 (user profile page) for technical feasibility.

Proposed features:
- Profile photo upload (max 5MB)
- Bio text (max 500 chars)
- Privacy toggle (public/private)

Constraints:
- Current storage: S3 (20GB used, 50GB limit)
- 200 active users
- Budget: No additional services

Identify risks and recommend approach.
```

### Expected Action

Agent performs feasibility analysis:

```markdown
## Feasibility Review: Epic #55 (User Profile Page)

### Feature 1: Profile Photo Upload

**Requirements:**
- 200 users × 5MB max = 1GB storage (worst case)
- Actual: ~200KB/photo = 40MB storage

**Storage Impact:**
- Current: 20GB / 50GB (40% used)
- After: 20.04GB / 50GB (40.08% used)
- **Status:** ✅ FEASIBLE (negligible impact)

**Technical Approach:**
```python
# Upload flow
1. Client → Pre-signed S3 URL (backend generates)
2. Client → Direct upload to S3
3. Client → Notify backend (save S3 key to DB)

# Benefits:
- No backend load (direct S3 upload)
- No file size limits on backend
- S3 handles image storage optimization
```

**Risks:**
- ⚠️ No image validation (malicious files)
- **Mitigation:** Lambda function to validate image format on upload

### Feature 2: Bio Text

**Storage Impact:**
- 200 users × 500 chars = 100KB (negligible)
- **Status:** ✅ FEASIBLE

**Technical Approach:**
```sql
-- Add column to users table
ALTER TABLE users ADD COLUMN bio TEXT CHECK(LENGTH(bio) <= 500);
```

**Risks:**
- ⚠️ XSS attacks (user input)
- **Mitigation:** Sanitize HTML, escape special chars

### Feature 3: Privacy Toggle

**Storage Impact:** 1 byte per user (200 bytes total)
- **Status:** ✅ FEASIBLE

**Technical Approach:**
```sql
ALTER TABLE users ADD COLUMN profile_visibility VARCHAR(10) DEFAULT 'public';
-- Values: 'public', 'private'
```

**Security Considerations:**
- Private profiles: Hide from search, direct URLs show "Profile is private"
- Public profiles: Visible to all (default)

### Overall Feasibility: ✅ APPROVED

**Estimated Effort:** 1 week (3 Stories)
**No blockers identified.**
**Recommended to proceed.**
```

Agent updates Epic:

```bash
gh issue comment 55 --body-file feasibility-review.md
gh label add 55 --label "architecture-approved"
```

---

## Example 3: Design Trade-off Analysis

### Prompt

```
[Role: Architect]

Story #60 (reports performance) has 2 proposed solutions:

Option A: Database indexing
- Cost: $0
- Effort: 2 days
- Expected improvement: 30s → 10s

Option B: Caching layer (Redis)
- Cost: $50/month
- Effort: 5 days
- Expected improvement: 30s → 2s

Business requirement: Load time < 3 seconds

Recommend approach with trade-off analysis.
```

### Expected Action

Agent performs trade-off analysis:

```markdown
## Trade-off Analysis: Story #60 (Reports Performance)

### Option A: Database Indexing

**Pros:**
- ✅ No additional cost
- ✅ Lower effort (2 days)
- ✅ Permanent improvement (indexes persist)

**Cons:**
- ❌ Only achieves 10s (does NOT meet < 3s requirement)
- ❌ Limited scalability (indexes help, but not enough for large datasets)

**Risk:**
- Does NOT meet business requirement (< 3s)

### Option B: Caching Layer (Redis)

**Pros:**
- ✅ Meets requirement (2s < 3s target)
- ✅ Scalable (handles growth)
- ✅ Proven technology (low risk)

**Cons:**
- ❌ Additional cost ($50/month = $600/year)
- ❌ More effort (5 days vs 2 days)
- ❌ Cache invalidation complexity (stale data risk)

**Risk:**
- Cache invalidation bugs (mitigated with TTL + event-driven invalidation)

### Option C: HYBRID (Recommended)

**Approach:** Indexing FIRST, then caching if needed

**Phase 1: Database Indexing (Week 1)**
- Effort: 2 days
- Cost: $0
- Expected: 30s → 10s

**Validation:** Test with production data
- If 10s acceptable: STOP (save $600/year)
- If < 3s required: Proceed to Phase 2

**Phase 2: Caching Layer (Week 2, if needed)**
- Effort: 3 days (reduced from 5 - indexes already exist)
- Cost: $50/month
- Expected: 10s → 2s

### Recommendation: HYBRID APPROACH

**Rationale:**
1. Indexing is low-hanging fruit (2 days, $0)
2. 10s may be "good enough" (validate with users)
3. If not, caching is still available (reduced effort)
4. Saves $600/year if indexing sufficient

**Decision Point:**
- After Phase 1: Measure actual performance
- If users satisfied with 10s: DONE
- If < 3s required: Proceed to Phase 2

### Implementation Plan

```sql
-- Phase 1: Add indexes
CREATE INDEX idx_reports_date ON reports(created_at DESC);
CREATE INDEX idx_reports_user ON reports(user_id, created_at DESC);

-- Measure query performance
EXPLAIN ANALYZE SELECT * FROM reports WHERE user_id = 123 ORDER BY created_at DESC;
```

**Success Metrics:**
- Query time < 3s (meets requirement)
- If not: Proceed to Redis caching
```

Agent updates Story:

```bash
gh issue comment 60 --body-file trade-off-analysis.md
gh label add 60 --label "architecture-approved,hybrid-approach"
```

---

## Input/Output Contract

### Input (Architect Receives)
- Story Issues from Project Manager
- Requirements and constraints
- Existing system context

### Output (Architect Creates)
- Technical design notes (architecture decisions)
- Feasibility assessments
- Trade-off analyses
- Implementation guidance for developers
- Risk identification and mitigation
- Testing strategies

---

## Role Transition

**Previous Role:** Project Manager  
**Next Role:** Implementer (executes design)  
**Handoff:** Architect provides design notes to Implementer, who implements according to architecture

**Architect does NOT:**
- ❌ Write production code (only examples/proofs-of-concept)
- ❌ Perform QA testing
- ❌ Deploy to production

**Architect focuses on:**
- ✅ Technical design and patterns
- ✅ Feasibility validation
- ✅ Trade-off analysis
- ✅ Risk identification
- ✅ Technology selection
- ✅ Integration patterns

---

## CLI Command Reference

### Add Architecture Notes to Story
```bash
gh issue comment <story-number> --body-file architecture-notes.md
gh label add <story-number> --label "architecture-approved"
```

### Create Architecture Decision Record (ADR)
```bash
cat > docs/adr/001-email-service-selection.md <<EOF
# ADR 001: Email Service Selection

## Status
Accepted

## Context
<reasoning>

## Decision
Use AWS SES for email delivery.

## Consequences
<pros and cons>
EOF

git add docs/adr/001-email-service-selection.md
git commit -m "docs: ADR 001 - Email service selection"
```

### Request Feasibility Review
```bash
gh issue comment <epic-number> \
  --body "@architect Please review feasibility before Story breakdown."
```

---

**Role Prompt Version:** 1.0  
**Last Updated:** January 2026  
**Framework:** space_framework
