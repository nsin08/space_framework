# Role Prompt Examples: CODEOWNER

**Role:** CODEOWNER (Architectural Governance)  
**Stage:** All Stages (Continuous Oversight)  
**Input:** Pull Requests affecting critical system components  
**Output:** Architectural approval/rejection for system-wide changes  

---

## Basic Invocation

```
[Role: CODEOWNER]

Review PR #<pr-number> for architectural impact.
```

---

## Example 1: Approve Architecture-Compliant Change

### Prompt

```
[Role: CODEOWNER]

Review PR #120 (add caching layer to reports service).

Modified files:
- services/reports_service.py (add Redis cache)
- config/redis.py (Redis configuration)
- tests/test_reports_cache.py (cache tests)

Architecture principles:
- Services should be stateless
- Caching via Redis (centralized)
- No in-memory caching (breaks horizontal scaling)

Validate: Does this PR follow architecture?
```

### Expected Action

Agent performs architectural review:

```markdown
## Architectural Review: PR #120 (Reports Caching)

### ✅ PASS: Architecture Compliance

#### Principle 1: Stateless Services

**Implementation:**
```python
# services/reports_service.py:L45-L50
redis_client = Redis(host=config.REDIS_HOST)

def get_report(user_id):
    cache_key = f"report:{user_id}"
    cached = redis_client.get(cache_key)
    if cached:
        return json.loads(cached)
```

**Analysis:**
- ✅ Uses Redis (centralized cache)
- ✅ No in-memory caching (no `@lru_cache` or dict caching)
- ✅ Service remains stateless
- **Verdict:** COMPLIANT

#### Principle 2: Centralized Caching

**Configuration:**
```python
# config/redis.py:L10-L15
REDIS_HOST = os.getenv('REDIS_HOST', 'redis.internal')
REDIS_PORT = 6379
REDIS_DB = 0
```

**Analysis:**
- ✅ Redis configuration centralized
- ✅ Environment-based config (not hardcoded)
- ✅ Shared Redis instance (no local Redis)
- **Verdict:** COMPLIANT

#### Principle 3: Horizontal Scalability

**Impact:**
- Multiple report service instances can share Redis cache
- No session affinity required (stateless)
- Cache invalidation works across instances
- **Verdict:** MAINTAINS SCALABILITY

### Code Quality

**Tests:**
- ✅ Cache hit/miss test coverage
- ✅ Cache invalidation tests
- ✅ Redis connection failure handling

**Documentation:**
- ✅ README updated with Redis setup
- ✅ Architecture decision recorded (ADR)

### Architectural Approval: ✅ APPROVED

**Reasoning:**
- Follows stateless service principle
- Uses centralized caching (Redis)
- Maintains horizontal scalability
- Complete test coverage
- Documentation updated

**No architectural concerns. Approved for merge.**
```

Agent approves PR:

```bash
gh pr review 120 --approve --body-file architectural-review.md
gh label add 120 --label "architecture-approved"
```

---

## Example 2: Reject Architecture-Violating Change

### Prompt

```
[Role: CODEOWNER]

Review PR #125 (optimize user service performance).

Modified files:
- services/user_service.py (add in-memory user cache)

Code:
```python
# In-memory cache for user data
USER_CACHE = {}

def get_user(user_id):
    if user_id in USER_CACHE:
        return USER_CACHE[user_id]
    user = db.query(User).get(user_id)
    USER_CACHE[user_id] = user
    return user
```

Architecture violation?
```

### Expected Action

Agent rejects PR:

```markdown
## Architectural Review: PR #125 (User Service Cache)

### ❌ FAIL: Architecture Violation

#### Issue: In-Memory Caching Breaks Stateless Service Principle

**Code:**
```python
# services/user_service.py:L25-L32
USER_CACHE = {}  # ❌ Module-level dict

def get_user(user_id):
    if user_id in USER_CACHE:
        return USER_CACHE[user_id]
```

**Violations:**

1. **Stateful Service** (🔴 CRITICAL)
   - Module-level `USER_CACHE` dict makes service stateful
   - Each instance has different cache state
   - Breaks horizontal scaling (cache inconsistency across instances)

2. **No Cache Invalidation** (🟡 HIGH)
   - Cache never expires
   - Stale data if user updated in database
   - No mechanism to clear cache

3. **Memory Leak Risk** (🟡 HIGH)
   - Unbounded dict growth (no size limit)
   - All users loaded = high memory usage
   - No eviction policy (LRU, TTL, etc.)

#### Impact on System Architecture

**Current Architecture:**
```
Load Balancer
  │
  ├─ User Service Instance 1 (Redis cache)
  ├─ User Service Instance 2 (Redis cache)
  └─ User Service Instance 3 (Redis cache)
```

**With This PR:**
```
Load Balancer
  │
  ├─ Instance 1 (USER_CACHE = {1: Alice})   ❌ Different cache
  ├─ Instance 2 (USER_CACHE = {2: Bob})     ❌ Different cache
  └─ Instance 3 (USER_CACHE = {})           ❌ Empty cache
```

**Problem:** User cache state differs across instances → inconsistent behavior

#### Required Changes

**Option 1: Use Redis (Recommended)**

```python
import redis
import json

redis_client = redis.Redis(host=config.REDIS_HOST)

def get_user(user_id):
    cache_key = f"user:{user_id}"
    cached = redis_client.get(cache_key)
    if cached:
        return json.loads(cached)
    
    user = db.query(User).get(user_id)
    redis_client.setex(cache_key, 300, json.dumps(user))  # 5-minute TTL
    return user
```

**Benefits:**
- Centralized cache (shared across instances)
- TTL (auto-expiration)
- Scalable

**Option 2: Remove Caching (Simplest)**

If performance acceptable without caching, remove it entirely.

### Architectural Decision: ❌ REJECTED

**Reasoning:**
- Violates stateless service principle
- Breaks horizontal scaling
- Introduces cache inconsistency
- Memory leak risk

**Required Action:**
- Replace in-memory cache with Redis
- OR remove caching entirely
- Update PR and re-submit for architectural review
```

Agent requests changes:

```bash
gh pr review 125 --request-changes --body-file architectural-review.md
gh label add 125 --label "architecture-violation"

gh issue comment <story-number> --body "❌ **Architectural Review: REJECTED**

PR #125 violates stateless service principle (in-memory caching).

See PR comments for required changes.

Blocking merge until architecture compliance."
```

---

## Example 3: Guide Architectural Refactor

### Prompt

```
[Role: CODEOWNER]

PR #130 (split monolith into microservices) proposes:

Current:
- monolith/ (single app with auth, users, orders, payments)

Proposed:
- services/auth/ (authentication service)
- services/users/ (user management)
- services/orders/ (order processing)
- services/payments/ (payment gateway)

Review architectural design and guide implementation.
```

### Expected Action

Agent provides architectural guidance:

```markdown
## Architectural Guidance: PR #130 (Microservices Split)

### Overall Direction: ✅ APPROVED (with Guidance)

**Rationale for Split:**
- Monolith has grown to 50K+ lines
- Different scaling needs (orders vs payments)
- Independent deployment desired
- Clear domain boundaries

**Approved to proceed, with architectural guidelines below.**

---

## Service Boundaries

### ✅ Good: Auth Service

**Responsibilities:**
- User authentication (login, logout)
- Token generation/validation
- Session management

**✅ Clear boundary** (no overlap with other services)

### ⚠️ Concern: Users vs Auth Overlap

**Current Proposal:**
- Auth: Login, tokens
- Users: Profile, settings

**Issue:** Where does "password reset" belong?
- Auth (authentication-related)?
- Users (user management)?

**Recommendation:**
- **Auth Service:** Login, logout, token management, password reset
- **Users Service:** Profile, settings, preferences (NO authentication)

**Reasoning:** Keep all authentication logic in one service.

### ✅ Good: Orders Service

**Responsibilities:**
- Order creation
- Order status
- Order history

**✅ Clear boundary**

### ⚠️ Concern: Orders vs Payments Coupling

**Issue:** Orders call Payments synchronously?
```python
# orders/service.py
def create_order(user_id, items):
    order = Order(user_id=user_id, items=items)
    db.save(order)
    
    # ❌ Synchronous call to Payments (tight coupling)
    payment_response = payments_service.charge(order.total)
    if payment_response.success:
        order.status = 'paid'
    return order
```

**Problem:** If Payments service down, order creation fails.

**Recommendation:** Use async messaging (event-driven)

```python
# orders/service.py
def create_order(user_id, items):
    order = Order(user_id=user_id, items=items, status='pending')
    db.save(order)
    
    # ✅ Publish event (async)
    event_bus.publish('order.created', order_id=order.id)
    return order

# payments/consumer.py
def on_order_created(event):
    order_id = event['order_id']
    result = charge_customer(order_id)
    event_bus.publish('payment.completed', order_id=order_id, status=result)

# orders/consumer.py
def on_payment_completed(event):
    order_id = event['order_id']
    order = db.get(Order, order_id)
    order.status = 'paid' if event['status'] == 'success' else 'failed'
    db.save(order)
```

**Benefits:**
- Services decoupled (Payments down → orders still created)
- Async processing (better performance)
- Event-driven architecture (scalable)

---

## Data Ownership

### Rule: Each Service Owns Its Data

**✅ Correct:**
- Auth Service: `auth_db` (users, sessions, tokens)
- Users Service: `users_db` (profiles, settings)
- Orders Service: `orders_db` (orders, line_items)
- Payments Service: `payments_db` (transactions, refunds)

**❌ Incorrect:**
- Services sharing same database
- Services directly querying other services' tables

### Data Access Pattern

**❌ Don't:**
```python
# orders/service.py
from users.models import User  # ❌ Cross-service DB access

user = User.query.get(user_id)  # ❌ Direct DB query
```

**✅ Do:**
```python
# orders/service.py
import requests

# API call to Users Service
response = requests.get(f"http://users-service/api/users/{user_id}")
user = response.json()
```

---

## Deployment Strategy

### Recommended: Strangler Fig Pattern

**Phase 1: Extract Auth Service**
- Deploy Auth as separate service
- Monolith calls Auth via API
- Test in production (low risk)

**Phase 2: Extract Users Service**
- Deploy Users service
- Migrate user profile endpoints

**Phase 3: Extract Orders, Payments**
- Most complex (payment handling)
- Migrate last (after Auth and Users stable)

### ❌ Don't: Big Bang Migration

- Migrating all services at once = high risk
- Hard to rollback
- Difficult to debug issues

---

## Architecture Approval: ✅ APPROVED (with Changes)

**Required Changes Before Merge:**
1. Clarify Auth vs Users boundary (password reset → Auth)
2. Implement event-driven Orders/Payments communication (not synchronous)
3. Ensure data ownership (separate databases per service)
4. Follow strangler fig pattern (incremental migration)

**Next Steps:**
1. Update PR with architectural feedback
2. Create ADR (Architecture Decision Record) documenting service boundaries
3. Re-submit for final architectural approval
4. Implement Phase 1 (Auth service) first
```

Agent comments on PR:

```bash
gh pr review 130 --comment --body-file architectural-guidance.md
gh label add 130 --label "architecture-review,guidance-provided"

gh issue comment <epic-number> --body "Microservices split reviewed by CODEOWNER.

Approved direction with architectural guidance provided.

See PR #130 for detailed recommendations.

Implementer: Please address feedback and resubmit."
```

---

## Input/Output Contract

### Input (CODEOWNER Receives)
- Pull Requests affecting critical/core components
- Architecture change proposals
- System-wide refactors

### Output (CODEOWNER Creates)
- Architectural approval/rejection
- Design guidance and recommendations
- Architecture Decision Records (ADRs)
- System-wide impact analysis

---

## Role Transition

**Triggered By:** Any role (Client, PO, PM, Architect, Implementer)  
**Next Role:** Continues to next stage (Reviewer, DevOps) if approved  
**Handoff:** CODEOWNER approves architecture, workflow continues

**CODEOWNER does NOT:**
- ❌ Implement changes
- ❌ Review non-architectural aspects (Reviewer does this)
- ❌ Deploy code (DevOps does this)

**CODEOWNER focuses on:**
- ✅ Architectural compliance (design principles)
- ✅ System-wide impact analysis
- ✅ Service boundaries and contracts
- ✅ Data ownership and access patterns
- ✅ Scalability and performance implications
- ✅ Technology stack consistency

---

## CLI Command Reference

### Review PR for Architecture Impact
```bash
gh pr view <pr-number>
gh pr diff <pr-number> --name-only  # See affected files
```

### Check Modified Core Components
```bash
# List files in PR affecting core architecture
gh pr diff <pr-number> --name-only | grep -E "(services|models|config|migrations)"
```

### Create Architecture Decision Record
```bash
cat > docs/adr/$(date +%Y%m%d)-<decision>.md <<EOF
# ADR: <Decision Title>

## Status
Accepted

## Context
<Why this decision is needed>

## Decision
<What was decided>

## Consequences
<Impact of this decision>
EOF
```

### Approve/Reject Architecture
```bash
gh pr review <pr-number> --approve --body "Architecture approved."
gh pr review <pr-number> --request-changes --body "Architecture violation: <details>"
```

---

## Architectural Review Checklist

```markdown
## Architectural Review Checklist

### Design Principles
- [ ] Follows system design patterns
- [ ] Maintains separation of concerns
- [ ] No tight coupling introduced
- [ ] Scalability not compromised

### Service Architecture (Microservices)
- [ ] Service boundaries clear
- [ ] Data ownership respected (no cross-service DB access)
- [ ] API contracts defined
- [ ] Event-driven patterns used (if applicable)

### Data Architecture
- [ ] Database schema changes reviewed
- [ ] Migrations tested
- [ ] Data integrity maintained
- [ ] No data duplication (unless intentional caching)

### Technology Stack
- [ ] Uses approved technologies
- [ ] No new dependencies without justification
- [ ] Security implications considered
- [ ] Performance implications analyzed

### Documentation
- [ ] ADR created (for significant changes)
- [ ] Architecture diagrams updated
- [ ] API documentation updated
```

---

**Role Prompt Version:** 1.0  
**Last Updated:** January 2026  
**Framework:** space_framework
