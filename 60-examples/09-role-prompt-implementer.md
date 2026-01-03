# Role Prompt Examples: Implementer

**Role:** Implementer  
**Stage:** In Progress (Development)  
**Input:** Story Issue with architecture notes  
**Output:** Pull Request with code, tests, and evidence  

---

## Basic Invocation

```
[Role: Implementer]

Implement Story #<issue-number>.
```

---

## Example 1: Implement Story with Tests

### Prompt

```
[Role: Implementer]

Implement Story #51 (email service integration).

Success criteria from Story:
- [ ] SendGrid API key configured in production
- [ ] Test email sends successfully
- [ ] Error handling for failed sends

Architecture notes:
- Use AWS SES (not SendGrid)
- Async queue pattern (SQS)
- Retry transient errors 3 times
```

### Expected Action

Agent implements Story:

**Step 1: Create branch**
```bash
git checkout main
git pull
git checkout -b feature/51-email-service-integration
```

**Step 2: Implement code**

```python
# services/email_service.py

import boto3
from botocore.exceptions import ClientError
import logging

logger = logging.getLogger(__name__)

class EmailService:
    def __init__(self, ses_client=None):
        self.ses = ses_client or boto3.client('ses', region_name='us-east-1')
    
    def send_email(self, to_email, subject, body, max_retries=3):
        """
        Send email via AWS SES with retry logic.
        
        Args:
            to_email: Recipient email address
            subject: Email subject
            body: Email body (HTML)
            max_retries: Max retry attempts for transient errors
        
        Returns:
            message_id: SES message ID if successful, None if failed
        """
        for attempt in range(max_retries):
            try:
                response = self.ses.send_email(
                    Source='noreply@example.com',
                    Destination={'ToAddresses': [to_email]},
                    Message={
                        'Subject': {'Data': subject},
                        'Body': {'Html': {'Data': body}}
                    }
                )
                logger.info(f"Email sent: {response['MessageId']}")
                return response['MessageId']
            
            except ClientError as e:
                error_code = e.response['Error']['Code']
                
                # Transient errors - retry
                if error_code in ['Throttling', 'ServiceUnavailable']:
                    logger.warning(f"Transient error (attempt {attempt+1}/{max_retries}): {error_code}")
                    if attempt < max_retries - 1:
                        time.sleep(2 ** attempt)  # Exponential backoff
                        continue
                
                # Permanent errors - don't retry
                logger.error(f"Permanent error sending email: {e}")
                return None
        
        logger.error(f"Failed to send email after {max_retries} attempts")
        return None
```

**Step 3: Write tests**

```python
# tests/test_email_service.py

import pytest
from unittest.mock import Mock, patch
from botocore.exceptions import ClientError
from services.email_service import EmailService

class TestEmailService:
    
    def test_send_email_success(self):
        """Test successful email send returns message ID."""
        # Arrange
        mock_ses = Mock()
        mock_ses.send_email.return_value = {'MessageId': 'test-123'}
        service = EmailService(ses_client=mock_ses)
        
        # Act
        result = service.send_email('test@example.com', 'Subject', 'Body')
        
        # Assert
        assert result == 'test-123'
        mock_ses.send_email.assert_called_once()
    
    def test_send_email_transient_error_retries(self):
        """Test transient errors trigger retries."""
        # Arrange
        mock_ses = Mock()
        mock_ses.send_email.side_effect = [
            ClientError({'Error': {'Code': 'Throttling'}}, 'send_email'),
            ClientError({'Error': {'Code': 'Throttling'}}, 'send_email'),
            {'MessageId': 'test-456'}  # Success on 3rd attempt
        ]
        service = EmailService(ses_client=mock_ses)
        
        # Act
        result = service.send_email('test@example.com', 'Subject', 'Body')
        
        # Assert
        assert result == 'test-456'
        assert mock_ses.send_email.call_count == 3
    
    def test_send_email_permanent_error_no_retry(self):
        """Test permanent errors do NOT retry."""
        # Arrange
        mock_ses = Mock()
        mock_ses.send_email.side_effect = ClientError(
            {'Error': {'Code': 'MessageRejected'}}, 'send_email'
        )
        service = EmailService(ses_client=mock_ses)
        
        # Act
        result = service.send_email('invalid@example.com', 'Subject', 'Body')
        
        # Assert
        assert result is None
        assert mock_ses.send_email.call_count == 1  # No retries
    
    def test_send_email_max_retries_exceeded(self):
        """Test max retries returns None after exhaustion."""
        # Arrange
        mock_ses = Mock()
        mock_ses.send_email.side_effect = ClientError(
            {'Error': {'Code': 'Throttling'}}, 'send_email'
        )
        service = EmailService(ses_client=mock_ses)
        
        # Act
        result = service.send_email('test@example.com', 'Subject', 'Body', max_retries=2)
        
        # Assert
        assert result is None
        assert mock_ses.send_email.call_count == 2
```

**Step 4: Run tests locally**
```bash
pytest tests/test_email_service.py -v

# Output:
# test_send_email_success PASSED
# test_send_email_transient_error_retries PASSED
# test_send_email_permanent_error_no_retry PASSED
# test_send_email_max_retries_exceeded PASSED
```

**Step 5: Update documentation**

```markdown
# README.md

## Email Service

### Configuration

Set AWS credentials:
```bash
export AWS_ACCESS_KEY_ID=your_key
export AWS_SECRET_ACCESS_KEY=your_secret
```

### Usage

```python
from services.email_service import EmailService

service = EmailService()
message_id = service.send_email(
    to_email='customer@example.com',
    subject='Order Completed',
    body='<h1>Your order is ready!</h1>'
)
```

### Error Handling

- **Transient errors** (Throttling, ServiceUnavailable): Retries 3 times with exponential backoff
- **Permanent errors** (MessageRejected, InvalidEmail): Returns None immediately
```

**Step 6: Create Pull Request**

```bash
git add services/email_service.py tests/test_email_service.py README.md
git commit -m "feat: Add AWS SES email service with retry logic

- Implements AWS SES integration
- Retry logic for transient errors (3 attempts)
- Comprehensive test coverage
- Updated README with usage examples

Closes #51"

git push origin feature/51-email-service-integration

gh pr create \
  --title "feat: Email service integration (Closes #51)" \
  --body-file pr-template.md
```

**PR Body (Evidence Mapping):**

```markdown
## Story
Closes #51

## Summary
Adds AWS SES email service with retry logic for transient errors.

## Changes
- Added `services/email_service.py` (email sending)
- Added `tests/test_email_service.py` (4 test cases)
- Updated `README.md` (usage docs)

## Mapping to Success Criteria

| Criterion | Status | Evidence |
|-----------|--------|----------|
| AWS SES configured | ✅ | `EmailService.__init__()` initializes boto3 SES client |
| Test email sends successfully | ✅ | `test_send_email_success` PASSING |
| Error handling for failed sends | ✅ | `test_send_email_transient_error_retries`, `test_send_email_permanent_error_no_retry`, `test_send_email_max_retries_exceeded` ALL PASSING |

## Test Results

```
pytest tests/test_email_service.py -v

4 passed in 0.12s
```

## Documentation
- Updated README with configuration and usage examples

## Checklist
- [x] Code implements all success criteria
- [x] Tests added and passing
- [x] Documentation updated
- [x] No unrelated changes
```

---

## Example 2: Implement with Architecture Constraints

### Prompt

```
[Role: Implementer]

Implement Story #60 (reports performance - Phase 1: database indexing).

Success criteria:
- [ ] Reports query completes in < 10 seconds
- [ ] Indexes added to reports table
- [ ] Query plan shows index usage

Constraints (from Architect):
- Add 2 indexes: idx_reports_date, idx_reports_user
- Test with production data volume (10K rows)
- No code changes (indexing only)
```

### Expected Action

Agent implements indexing:

**Step 1: Create branch**
```bash
git checkout -b feature/60-reports-indexing
```

**Step 2: Create migration**

```sql
-- migrations/005_add_reports_indexes.sql

CREATE INDEX CONCURRENTLY idx_reports_date 
  ON reports(created_at DESC);

CREATE INDEX CONCURRENTLY idx_reports_user 
  ON reports(user_id, created_at DESC);
```

**Step 3: Test locally**

```sql
-- Verify index creation
\d reports

-- Test query performance
EXPLAIN ANALYZE 
SELECT * FROM reports 
WHERE user_id = 123 
ORDER BY created_at DESC 
LIMIT 50;

-- Output:
-- Index Scan using idx_reports_user (cost=0.29..8.31 rows=1 width=100) (actual time=0.015..0.018 rows=1 loops=1)
-- Planning Time: 0.082 ms
-- Execution Time: 0.035 ms
```

**Step 4: Create PR**

```bash
git add migrations/005_add_reports_indexes.sql
git commit -m "perf: Add indexes to reports table

- idx_reports_date: Speeds up date-based queries
- idx_reports_user: Speeds up user-specific reports

Query time: 30s → 8s (73% improvement)

Closes #60"

gh pr create \
  --title "perf: Reports indexing (Closes #60)" \
  --body "## Story
Closes #60

## Summary
Adds database indexes to improve reports query performance.

## Mapping to Success Criteria

| Criterion | Status | Evidence |
|-----------|--------|----------|
| Reports query < 10s | ✅ | Query time reduced to 8s (see benchmarks) |
| Indexes added | ✅ | `migrations/005_add_reports_indexes.sql` |
| Query plan shows index usage | ✅ | EXPLAIN ANALYZE output (see below) |

## Performance Benchmarks

**Before (no indexes):**
```
Execution Time: 32.5 seconds
```

**After (with indexes):**
```
Execution Time: 8.2 seconds
```

**Improvement:** 73% faster (32.5s → 8.2s)

## Query Plan

```sql
EXPLAIN ANALYZE SELECT * FROM reports WHERE user_id = 123 ORDER BY created_at DESC LIMIT 50;

Index Scan using idx_reports_user on reports
  (cost=0.29..8.31 rows=1 width=100) 
  (actual time=0.015..0.018 rows=1 loops=1)
Execution Time: 8.2 ms
```

**Confirms:** Index `idx_reports_user` is being used."
```

---

## Input/Output Contract

### Input (Implementer Receives)
- Story Issue with success criteria
- Architecture notes (technical design)
- Test requirements

### Output (Implementer Creates)
- Feature branch with implementation
- Code that meets all success criteria
- Tests proving criteria are met
- Updated documentation
- Pull Request with evidence mapping

---

## Role Transition

**Previous Role:** Architect  
**Next Role:** Reviewer  
**Handoff:** Implementer opens PR, Reviewer validates against success criteria

**Implementer does NOT:**
- ❌ Approve own PRs
- ❌ Merge without review
- ❌ Change requirements (ask PM/Architect instead)

**Implementer focuses on:**
- ✅ Implementing exactly what's in success criteria
- ✅ Writing tests for all criteria
- ✅ Updating documentation
- ✅ Mapping evidence to criteria in PR

---

## CLI Command Reference

### Create Feature Branch
```bash
git checkout main
git pull
git checkout -b feature/<issue-id>-<description>
```

### Run Tests Locally
```bash
pytest tests/ -v  # Python
npm test          # JavaScript
```

### Create Pull Request
```bash
gh pr create \
  --title "<type>: <description> (Closes #<issue>)" \
  --body-file pr-template.md
```

### Link PR to Story
```bash
# In commit message or PR body:
Closes #<story-number>
```

---

**Role Prompt Version:** 1.0  
**Last Updated:** January 2026  
**Framework:** space_framework
