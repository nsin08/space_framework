# Complete Workflow Example: All 10 Roles

**Feature:** Add Health Check Endpoint  
**Duration:** End-to-End (Intake → Released)  
**Roles:** All 10 roles in sequence  

---

## Overview

This example demonstrates a complete feature lifecycle with all 10 roles:

```
Client → Product Owner → Project Manager → Architect → Implementer → Reviewer → Pen Tester → CODEOWNER → DevOps → (back to Product Owner for validation)
```

---

## Stage 1: Intake (Client + Product Owner)

### Role 1: Client (Problem Definition)

**Prompt:**
```
[Role: Client]

Our monitoring system needs a way to check if the API is healthy.

Why: We have no automated way to detect service outages.

Expected: An endpoint that returns service status.
```

**Action: Create Idea Issue**

```bash
gh issue create \
  --title "Health check endpoint for monitoring" \
  --label "intake,idea" \
  --body "## Problem
No automated way to check if API is healthy.

## Proposed Solution
Add /health endpoint that returns service status.

## Success Criteria
- Endpoint returns 200 when service healthy
- Response includes timestamp and version

## Impact
Blocking production monitoring setup."

# Output: Created issue #10
```

---

### Role 2: Product Owner (Business Value)

**Prompt:**
```
[Role: Product Owner]

Review Idea #10 and convert to Epic with business justification.

Business context:
- Monitoring contract requires health endpoint
- $5K/month monitoring service waiting on this
- SLA requires 99.9% uptime tracking
```

**Action: Create Epic**

```bash
gh issue create \
  --title "Epic: Service Health Monitoring" \
  --label "epic,spec-ready" \
  --body "## Business Value

**Problem:** No health check endpoint (blocking $5K/month monitoring contract).

**Value:**
- Enable production monitoring (99.9% SLA tracking)
- Detect outages within 1 minute (vs 30+ minutes manual checks)
- Unblock monitoring contract ($5K/month recurring revenue)

**ROI:** $60K annual revenue vs $2K implementation cost

## Success Criteria

- [ ] GET /health returns 200 when service healthy
- [ ] Response includes: {status, timestamp, version}
- [ ] Monitoring system integrated (calls /health every 60s)

## Non-Goals

- Detailed diagnostics (future phase)
- Authentication (public endpoint)
- Historical health data (monitoring system handles this)

## Parent
Idea: #10"

# Output: Created issue #11 (Epic)

gh issue close 10 --reason "converted to Epic #11"
```

---

## Stage 2: Spec Ready (Project Manager + Architect)

### Role 3: Project Manager (Story Breakdown)

**Prompt:**
```
[Role: Project Manager]

Break Epic #11 into Stories.

Constraints:
- Must ship this week (monitoring contract deadline)
- Team: 1 developer available
```

**Action: Create Stories**

```bash
# Story 1: Implement health endpoint
gh issue create \
  --title "Story: Implement /health endpoint" \
  --label "story,spec-ready" \
  --milestone "Sprint 5" \
  --body "## Parent Epic
#11

## Success Criteria
- [ ] GET /health returns 200 OK
- [ ] Response JSON: {status: ok, timestamp: ISO8601, version: X.Y.Z}
- [ ] Tests added and passing

## Estimate
3 points (1 day)

## Dependencies
None"

# Output: Created issue #12 (Story)

gh issue comment 11 --body "Epic broken down into Story: #12"
```

---

### Role 4: Architect (Technical Design)

**Prompt:**
```
[Role: Architect]

Design technical approach for Story #12 (health endpoint).

Constraints:
- Existing stack: Python/Flask
- Should be lightweight (< 10ms response time)
- No database queries (must work if DB down)
```

**Action: Add Architecture Notes**

```bash
gh issue comment 12 --body "## Architecture Notes

### Endpoint Design

\`\`\`python
@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'ok',
        'timestamp': datetime.utcnow().isoformat(),
        'version': app.config['VERSION']
    }), 200
\`\`\`

### Key Decisions

1. **No Database Check:** Health endpoint must respond even if DB down (monitoring needs to detect partial outages)
2. **Lightweight:** < 10ms response (no external dependencies)
3. **Public Endpoint:** No authentication (monitoring system needs unauthenticated access)

### Testing Strategy

- Unit test: Verify JSON structure
- Integration test: Verify 200 status
- Load test: Verify < 10ms under load"

gh label add 12 --label "architecture-approved"
```

---

## Stage 3: In Progress (Implementer)

### Role 5: Implementer (Development)

**Prompt:**
```
[Role: Implementer]

Implement Story #12 per architecture notes.
```

**Action: Create Branch + Implementation**

```bash
git checkout -b feature/12-health-endpoint
```

**File: `api/health.py`**
```python
from flask import jsonify
from datetime import datetime
import os

def register_health_routes(app):
    @app.route('/health', methods=['GET'])
    def health():
        """
        Health check endpoint for monitoring.
        
        Returns:
            JSON: {status, timestamp, version}
            Status: 200 OK
        """
        return jsonify({
            'status': 'ok',
            'timestamp': datetime.utcnow().isoformat() + 'Z',
            'version': os.getenv('APP_VERSION', '1.0.0')
        }), 200
```

**File: `tests/test_health.py`**
```python
import pytest
from datetime import datetime
from api import create_app

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    return app.test_client()

def test_health_returns_200(client):
    """Test health endpoint returns 200 OK."""
    response = client.get('/health')
    assert response.status_code == 200

def test_health_json_structure(client):
    """Test health response includes required fields."""
    response = client.get('/health')
    data = response.get_json()
    
    assert 'status' in data
    assert 'timestamp' in data
    assert 'version' in data

def test_health_status_ok(client):
    """Test health status is 'ok'."""
    response = client.get('/health')
    data = response.get_json()
    assert data['status'] == 'ok'

def test_health_timestamp_format(client):
    """Test timestamp is ISO8601 format."""
    response = client.get('/health')
    data = response.get_json()
    
    # Parse timestamp (should not raise exception)
    datetime.fromisoformat(data['timestamp'].replace('Z', '+00:00'))

def test_health_version_present(client):
    """Test version is returned."""
    response = client.get('/health')
    data = response.get_json()
    assert len(data['version']) > 0
```

**Run tests:**
```bash
pytest tests/test_health.py -v

# Output:
# tests/test_health.py::test_health_returns_200 PASSED
# tests/test_health.py::test_health_json_structure PASSED
# tests/test_health.py::test_health_status_ok PASSED
# tests/test_health.py::test_health_timestamp_format PASSED
# tests/test_health.py::test_health_version_present PASSED
# 5 passed in 0.18s
```

**Update README:**
```markdown
## API Endpoints

### Health Check

**Endpoint:** `GET /health`  
**Authentication:** None (public)  
**Purpose:** Service health monitoring  

**Response:**
```json
{
  "status": "ok",
  "timestamp": "2026-01-03T10:30:00Z",
  "version": "1.0.0"
}
```

**Example:**
```bash
curl https://api.example.com/health
```
```

**Create Pull Request:**
```bash
git add api/health.py tests/test_health.py README.md
git commit -m "feat: Add /health endpoint for monitoring

- Implements GET /health (returns 200 OK)
- Returns JSON with status, timestamp, version
- 5 comprehensive test cases
- Updated README with usage example

Closes #12"

git push origin feature/12-health-endpoint

gh pr create \
  --title "feat: Health check endpoint (Closes #12)" \
  --body "## Story
Closes #12

## Summary
Adds /health endpoint for production monitoring.

## Mapping to Success Criteria

| Criterion | Status | Evidence |
|-----------|--------|----------|
| GET /health returns 200 OK | ✅ | test_health_returns_200 (tests/test_health.py:L10-L13) PASSING |
| Response includes status, timestamp, version | ✅ | test_health_json_structure (tests/test_health.py:L15-L22) PASSING |
| Status is 'ok' | ✅ | test_health_status_ok (tests/test_health.py:L24-L28) PASSING |
| Timestamp is ISO8601 | ✅ | test_health_timestamp_format (tests/test_health.py:L30-L37) PASSING |
| Version present | ✅ | test_health_version_present (tests/test_health.py:L39-L43) PASSING |

## Test Results

\`\`\`
pytest tests/test_health.py -v

5 passed in 0.18s
\`\`\`

## Documentation
- Updated README with /health endpoint usage

## Performance
- Response time: ~5ms (well under 10ms requirement)"

# Output: Created PR #75
```

---

## Stage 4: In Review (Reviewer + Pen Tester + CODEOWNER)

### Role 6: Reviewer (Code Review)

**Prompt:**
```
[Role: Reviewer]

Review PR #75 (health endpoint).
```

**Action: Validate Evidence**

```bash
gh pr checkout 75
pytest tests/test_health.py -v

# Output: 5 passed

gh pr review 75 --approve --body "## Review Approval

✅ **All success criteria met**

### Validation
1. Returns 200 OK: ✅ test_health_returns_200 PASSING
2. JSON structure: ✅ test_health_json_structure PASSING  
3. All fields present: ✅ PASSING

### Tests
- ✅ 5/5 tests passing
- ✅ CI passing

### Documentation
- ✅ README updated

**Approved for merge.**"
```

---

### Role 7: Pen Tester (Security Review)

**Prompt:**
```
[Role: Pen Tester]

Perform security review of PR #75 (health endpoint).
```

**Action: Security Assessment**

```bash
gh pr review 75 --approve --body "## Security Review

### ✅ PASS: No Security Concerns

**Endpoint Analysis:**
- Public endpoint (no authentication) - ✅ Appropriate for health check
- No user input - ✅ No injection risks
- No sensitive data - ✅ Only status/version exposed
- Read-only - ✅ No state changes

**Information Disclosure:**
- Version number exposed - ✅ Acceptable (common practice)
- Timestamp exposed - ✅ Public information

**DoS Protection:**
- Lightweight (<10ms) - ✅ Low DoS risk
- No database queries - ✅ Cannot be used to DoS backend

### Recommendation

✅ **Approved from security perspective.**

No security concerns identified."
```

---

### Role 8: CODEOWNER (Architectural Review)

**Prompt:**
```
[Role: CODEOWNER]

Review PR #75 for architectural compliance.
```

**Action: Architecture Validation**

```bash
gh pr review 75 --approve --body "## Architectural Review

### ✅ PASS: Architecture Compliance

**Design Principles:**
- Lightweight endpoint (✅ <10ms response)
- No external dependencies (✅ No DB queries)
- Public access (✅ Monitoring requirement)

**Code Quality:**
- Follows Flask patterns (✅)
- Clear separation of concerns (✅)
- Comprehensive tests (✅)

### Architectural Approval

✅ **Approved for merge.**

No architectural concerns."
```

---

## Stage 5: Done → Released (DevOps)

### Role 9: DevOps (Deployment)

**Prompt:**
```
[Role: DevOps]

Merge and deploy PR #75.
```

**Action: Deploy to Production**

**Step 1: Merge PR**
```bash
gh pr merge 75 --squash --delete-branch

# Output: Merged PR #75
```

**Step 2: Deploy to Staging**
```bash
gh workflow run deploy-staging.yml
gh run watch

# Output: Staging deployment succeeded
```

**Step 3: Smoke Test**
```bash
curl https://staging.example.com/health

# Output:
# {"status": "ok", "timestamp": "2026-01-03T10:45:00Z", "version": "1.1.0"}
```

✅ Staging validation PASS

**Step 4: Deploy to Production**
```bash
gh workflow run deploy-production.yml
gh run watch

# Output: Production deployment succeeded
```

**Step 5: Verify Production**
```bash
curl https://api.example.com/health

# Output:
# {"status": "ok", "timestamp": "2026-01-03T11:00:00Z", "version": "1.1.0"}
```

✅ Production deployment VERIFIED

**Step 6: Create Release**
```bash
gh release create v1.1.0 \
  --title "Release 1.1.0: Health Check Endpoint" \
  --notes "## Features

- **Health Check Endpoint** (#12, #11)
  - GET /health returns service status
  - Enables production monitoring (99.9% SLA tracking)
  - Response time: <10ms
  
## Changes

- Added \`api/health.py\` (health endpoint)
- Added \`tests/test_health.py\` (5 test cases)
- Updated README with /health documentation

## Deployment

- Deployed: $(date)
- Build: $(git rev-parse --short HEAD)

## Business Impact

- Unblocks $5K/month monitoring contract
- Enables 99.9% SLA tracking

## Contributors

- @implementer (development)
- @reviewer (code review)
- @pentester (security review)
- @codeowner (architecture review)
- @devops (deployment)"

git tag v1.1.0
git push origin v1.1.0
```

**Step 7: Close Story**
```bash
gh issue close 12 --reason "completed" --comment "Deployed to production in release v1.1.0.

Deployment timeline:
- Staging: $(date -d '15 minutes ago')
- Production: $(date)
- Release: https://github.com/org/repo/releases/tag/v1.1.0

Smoke tests: ✅ PASS
Production verified: ✅

/health endpoint live at: https://api.example.com/health"
```

---

## Stage 6: Post-Release Validation (Product Owner)

### Role 10: Product Owner (Feature Validation)

**Prompt:**
```
[Role: Product Owner]

Validate Epic #11 (Health Monitoring) meets business requirements.
```

**Action: Validate and Close Epic**

```bash
# Test health endpoint
curl https://api.example.com/health

# Output:
# {"status": "ok", "timestamp": "2026-01-03T11:15:00Z", "version": "1.1.0"}

# Verify monitoring system integration
curl https://monitoring.example.com/api/status

# Output:
# {"service": "api.example.com", "status": "healthy", "last_check": "2026-01-03T11:15:30Z"}
```

**Validation Results:**
- ✅ GET /health returns 200 (working)
- ✅ Response includes status, timestamp, version (correct format)
- ✅ Monitoring system integrated (calling /health every 60s)

**Close Epic:**
```bash
gh issue close 11 --reason "completed" --comment "Epic COMPLETED - All success criteria met.

### Validation

✅ Health endpoint deployed and working  
✅ Monitoring system integrated  
✅ $5K/month contract unblocked  
✅ 99.9% SLA tracking enabled  

### Business Impact

- **Revenue:** $5K/month monitoring contract signed
- **Operational:** Outage detection: 30+ min → 1 min
- **ROI:** $60K annual revenue vs $2K implementation cost

### Release

Deployed in v1.1.0: https://github.com/org/repo/releases/tag/v1.1.0

**Feature validated and accepted.**"
```

---

## Summary: Complete Workflow

| Stage | Roles | Duration | Key Artifacts |
|-------|-------|----------|---------------|
| **Intake** | Client, Product Owner | 1 hour | Idea #10, Epic #11 |
| **Spec Ready** | Project Manager, Architect | 2 hours | Story #12, Architecture notes |
| **In Progress** | Implementer | 1 day | Branch, Code, Tests, PR #75 |
| **In Review** | Reviewer, Pen Tester, CODEOWNER | 2 hours | 3 approvals |
| **Released** | DevOps | 1 hour | Merged PR, v1.1.0 release |
| **Validation** | Product Owner | 30 min | Epic closed |

**Total Time:** ~2 days (1 day dev, 1 day review/deploy)  
**Total Issues Created:** 2 (Idea, Epic, Story)  
**Total PRs:** 1  
**Total Reviews:** 3 (Code, Security, Architecture)  
**Final State:** Deployed to production, Epic closed  

---

## Key Takeaways

### 1. Clear Role Boundaries
Each role has specific responsibilities:
- **Client:** Problem definition
- **Product Owner:** Business value
- **Project Manager:** Story breakdown
- **Architect:** Technical design
- **Implementer:** Code + tests
- **Reviewer:** Code quality validation
- **Pen Tester:** Security validation
- **CODEOWNER:** Architectural governance
- **DevOps:** Deployment

### 2. Evidence-Driven Development
Every success criterion maps to concrete evidence:
- Test names (test_health_returns_200)
- File:line references (tests/test_health.py:L10-L13)
- Status (PASSING/FAILING)

### 3. Traceability
Complete audit trail:
- Idea #10 → Epic #11 → Story #12 → PR #75 → Release v1.1.0
- Every artifact linked to parent

### 4. Multi-Stage Review
3 independent reviews before production:
1. Code quality (Reviewer)
2. Security (Pen Tester)
3. Architecture (CODEOWNER)

### 5. Business Value Validation
Product Owner validates feature meets original business requirements post-deployment.

---

**Workflow Example Version:** 1.0  
**Last Updated:** January 2026  
**Framework:** space_framework

**This is how space_framework works end-to-end.**
