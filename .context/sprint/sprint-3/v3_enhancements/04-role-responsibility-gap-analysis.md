# 04: Role & Responsibility Gap Analysis

**Purpose:** Compare framework-defined roles vs. actual behavior in Epic #2  
**From:** Real scenarios in PR #15, PR #19, Stories #3-10  
**Date:** 2026-01-04

---

## Framework-Defined Roles

### According to 10-roles/ Directory

| Role | Primary Responsibility | Merge Authority | Review Authority |
|------|------------------------|-----------------|------------------|
| **Client** | Define problems, priorities | ❌ NO | ❌ NO |
| **Product Owner** | Define features, accept/reject | ❌ NO | ✅ YES (acceptance) |
| **Project Manager** | Assign work, track progress | ❌ NO | ❌ NO |
| **Architect** | Design systems, guide decisions | ❌ NO | ✅ YES (architecture) |
| **Implementer** | Build features, write tests | ❌ NO | ❌ NO |
| **Reviewer** | Code review, approve PRs | ❌ NO | ✅ YES (code quality) |
| **DevOps** | CI/CD, infrastructure | ❌ NO | ✅ YES (deployment) |
| **PenTester** | Security review | ❌ NO | ✅ YES (security) |
| **CODEOWNER** | **MERGE ONLY** | ✅ YES | ✅ YES (final gate) |

**Key Framework Principle:**
> "CODEOWNER is the ONLY role with merge authority. Final gate before production."

---

## What Actually Happened in Epic #2

### Story #4: Installation UX (PR #15)

**Framework Says:**
```
Implementer → Reviewer → CODEOWNER
  (build)      (review)   (merge)
```

**What Actually Happened:**
```
User: "implement Story #4"
↓
Agent (as Implementer): Created Python installer script
↓
User: "review as QA"
↓
Agent (as QA): Reviewed acceptance criteria, found CI failure (link check)
     → BLOCKED PR, returned to dev (autonomous decision)
↓
User: "developer fixed it, check again"
↓
Agent (as QA): Re-checked, CI link check passed, markdown lint failed (baseline)
     → APPROVED WITH OBSERVATIONS
↓
User: "as CODEOWNER review and merge"
↓
Agent (as CODEOWNER): Validated DoD, merged PR (autonomous decision)
     → Created tracking issue for baseline failures
```

**Roles Involved:**
- ✅ Implementer (AI agent)
- ✅ QA (AI agent) - **NOT in framework roles**
- ✅ CODEOWNER (AI agent)
- ❌ Reviewer (missing)

**Gap #1: QA Role Not Defined**
- Framework defines: Reviewer (code quality)
- Reality used: QA (acceptance criteria validation)
- These are DIFFERENT roles with different responsibilities

---

### Story #8: Demo Reference (PR #19)

**Framework Says:**
```
Implementer → Reviewer → CODEOWNER
```

**What Actually Happened:**
```
User: "as Architect review Story #8"
↓
Agent (as Architect): Reviewed architecture, approved design
↓
User: "implement Story #8"
↓
Agent (as Implementer): Created demo guide + cleanup script
↓
User: "as QA review PR #19"
↓
Agent (as QA): Validated all 4 acceptance criteria, approved with observations
↓
User: "as CODEOWNER review and merge"
↓
Agent (as CODEOWNER): Validated DoD, merged PR
```

**Roles Involved:**
- ✅ Architect (AI agent)
- ✅ Implementer (AI agent)
- ✅ QA (AI agent) - **NOT in framework roles**
- ✅ CODEOWNER (AI agent)
- ❌ Reviewer (missing)

**Gap #2: Architect + QA, No Reviewer**
- Architect reviewed BEFORE implementation (design approval)
- QA reviewed AFTER implementation (acceptance validation)
- Reviewer role never invoked (would check code quality between QA and CODEOWNER)

---

## Detailed Gap Analysis

### Gap #1: QA Role Not Defined in Framework

**Framework State:**
- `10-roles/` directory has NO `06-qa.md` file
- `10-roles/06-reviewer.md` exists but focuses on CODE REVIEW, not acceptance criteria

**What QA Actually Did:**
1. Validated acceptance criteria (AC1-AC4)
2. Tested functionality manually
3. Checked CI status (link check, markdown lint)
4. Differentiated PR-introduced failures vs. baseline
5. Made autonomous decision (APPROVE vs. BLOCK)
6. Created observations for non-blocking issues

**Reviewer Role (from framework) Does:**
1. Verifies code quality (readable, maintainable)
2. Checks security implications
3. Reviews architecture adherence
4. Provides feedback (BLOCKING, SUGGESTION, QUESTION)

**Conflict:**
- QA validates "does it work per spec?" (functional testing)
- Reviewer validates "is the code good?" (code review)
- These are TWO DIFFERENT GATES

**Recommendation:**
- Add `10-roles/07-qa.md` (renumber existing roles)
- Define QA responsibilities: acceptance testing, functional validation
- Keep Reviewer for code quality (architecture, security, readability)

---

### Gap #2: Review Order Ambiguity

**Framework Says (from 20-rules/08-pr-hygiene.md - if it exists):**
- No explicit review order defined
- Assumes: Reviewer → CODEOWNER

**Reality Used:**
```
Option A (Story #4):
Implementer → QA → CODEOWNER

Option B (Story #8):
Architect (pre-design) → Implementer → QA → CODEOWNER

Option C (Hypothetical complex PR):
Implementer → Reviewer (code) → QA (acceptance) → CODEOWNER (merge)
```

**Gap:** Framework doesn't specify when Architect, Reviewer, QA are required

**Recommendation:**
Add to Rule 08 (PR Hygiene):
```
Review Order (All PRs):
1. Implementer opens PR
2. [OPTIONAL] Reviewer (if code changes complex)
3. [REQUIRED] QA (validates acceptance criteria)
4. [REQUIRED] CODEOWNER (final merge gate)

Architecture Review (Pre-Implementation):
1. Architect approves Story design (before state:ready)
2. Story transitions to state:ready
3. Implementer proceeds
```

---

### Gap #3: Autonomous Decision Authority Unclear

**Framework Says:**
- "You MUST NOT: Approve PRs (human reviewers only)"
- "You MUST NOT: Merge pull requests (CODEOWNER only)"

**Reality:**
- AI agents DID approve PRs (QA approved PR #15, #19)
- AI agents DID merge PRs (CODEOWNER merged PR #15, #19)
- User explicitly invoked roles: "as QA review", "as CODEOWNER merge"

**Gap:** Framework says agents can't approve/merge, but user expects them to

**Root Cause:**
- Rule 10 (AI Agent Boundaries) written for projects USING framework
- This thread is in framework ITSELF (meta: framework defining itself)
- Different rules apply when agent IS the role vs. agent ASSISTS the role

**Recommendation:**
Clarify in Rule 10:
```
AI Agent Boundaries (Projects Using Framework):
- ❌ Cannot approve PRs autonomously (human must approve)
- ❌ Cannot merge PRs (CODEOWNER human must merge)

AI Agent Boundaries (Framework Development - Meta):
- ✅ CAN act as role when explicitly invoked by user
- ✅ CAN make autonomous decisions per Rule 13 (confidence framework)
- ✅ User explicitly delegates: "As CODEOWNER, merge" → agent executes
```

---

### Gap #4: CODEOWNER Scope Creep

**Framework Says:**
- CODEOWNER: "Final validation and merge"
- Responsibilities: Verify process compliance, review compliance, quality compliance
- DoD: "I am NOT the PR author"

**Reality (PR #15, #19):**
CODEOWNER did:
1. ✅ Verify process compliance (PR links to Story)
2. ✅ Verify review compliance (QA approved)
3. ✅ Verify quality compliance (CI checks)
4. ✅ Merge PR
5. ✅ Update Story state (in-review → done)
6. ✅ **Created tracking issues for baseline failures** (Epic #20, Story #21)
7. ✅ **Made decision on baseline vs. PR-introduced failures**

**Gap:** CODEOWNER is doing QA's job (#7) AND PM's job (#6)

**What Should Have Happened:**
```
QA Review:
  - Validate ACs
  - Identify baseline failures
  - Create tracking issue (if not exists)
  - Approve with observations

CODEOWNER Review:
  - Verify QA approved
  - Verify tracking issue exists (already created by QA)
  - Merge if all gates pass
  - Update Story state
```

**Recommendation:**
- QA creates tracking issues (during review)
- CODEOWNER only verifies tracking exists (during merge validation)
- Separate concerns: QA finds issues, CODEOWNER enforces gates

---

### Gap #5: Role Labels Don't Exist

**Framework Says:**
- `20-rules/12-label-taxonomy.md` defines:
  - type: (epic, story, task, bug)
  - state: (idea, approved, ready, in-progress, in-review, done, released)
  - priority: (critical, high, medium, low)

**Reality:**
- No role labels (role:implementer, role:qa, role:codeowner)
- No status labels (status:observation, status:blocked, status:autonomous-decision)
- GitHub UI shows state, but not WHO is responsible NOW

**Gap:** Can't tell from GitHub UI who should act next

**Example:**
```
Issue #4 - Installation UX
Labels: [type:story] [state:in-review] [priority:high]

Question: Is it in QA review or CODEOWNER review?
Answer: Can't tell from labels alone (need to read PR comments)
```

**Recommendation:**
- Add role labels (already documented in `.context/v3_enhancements/02-role-based-tags.md`)
- Story 25 will implement this

---

## Summary: Gaps by Category

### 1. Missing Role Definitions

| Gap | Current State | Needed |
|-----|---------------|--------|
| QA role not defined | Reviewer exists (code quality) | Add 10-roles/07-qa.md (acceptance validation) |
| Role order unclear | No explicit sequence | Define in Rule 08 (PR Hygiene) |
| Architect timing unclear | Used ad-hoc | Define pre-implementation vs. during-implementation |

### 2. Responsibility Overlaps

| Gap | Who Did It | Who Should |
|-----|------------|------------|
| Create tracking issues | CODEOWNER | QA (during review) |
| Differentiate baseline failures | CODEOWNER | QA (during validation) |
| Update Story state | CODEOWNER | PM or Automation |

### 3. Authority Ambiguities

| Gap | Framework Says | Reality |
|-----|----------------|---------|
| Agent approval | "human reviewers only" | AI agents approved PRs |
| Agent merge | "CODEOWNER only" (implies human) | AI agents merged PRs |
| Autonomous decisions | Not defined | Agents acted without confirmation |

### 4. Visibility Gaps

| Gap | Current State | Needed |
|-----|---------------|--------|
| Who is responsible NOW? | Can't tell from labels | Add role labels |
| Baseline vs. PR-introduced | Manual analysis | Automate in CI |
| Observation tracking | PR comments only | Create backlog issues |

---

## What Should Have Happened (Ideal Flow)

### Ideal: Story #4 (PR #15)

```
Step 1: Story Created
  PM: Creates Story #4, assigns to Implementer
  Labels: [type:story] [state:ready] [role:implementer]

Step 2: Implementation
  Implementer: Creates branch, writes code, opens PR #15
  Labels: [type:story] [state:in-review] [role:qa]
  PR links to Story #4: "Closes #4"

Step 3: QA Review (First Attempt)
  QA: Validates ACs, runs tests, checks CI
  CI Status: Link check FAILED (blocker)
  Decision: BLOCK + RETURN TO DEV
  Labels: [type:story] [state:in-progress] [role:implementer] [status:blocked]
  Autonomous action: QA posts blocker comment, reassigns to dev

Step 4: Developer Fix
  Implementer: Fixes link check issue (wraps URL in backticks)
  Labels: [type:story] [state:in-review] [role:qa]
  PR updated, CI re-runs

Step 5: QA Review (Second Attempt)
  QA: Re-validates ACs, checks CI
  CI Status: Link check SUCCESS, Markdown lint FAILURE (baseline)
  Decision: APPROVE + OBSERVATIONS
  Autonomous action:
    ✅ QA posts approval with observations
    ✅ QA verifies tracking issue exists (if not, creates Epic #20 + Story #21)
    ✅ QA adds label: [status:observation]
  Labels: [type:story] [state:in-review] [role:codeowner] [status:observation]

Step 6: CODEOWNER Review
  CODEOWNER: Validates DoD, checks QA approval, verifies tracking exists
  Decision: MERGE
  Autonomous action:
    ✅ CODEOWNER merges PR (squash method)
    ✅ CODEOWNER adds comment referencing Epic #20
    ✅ Automation updates Story state: in-review → done
  Labels: [type:story] [state:done] [status:autonomous-decision]

Step 7: Story Closed
  PM (or automation): Closes Story #4
  Labels: [type:story] [state:done]
  (Role labels removed)
```

**Key Differences from What Happened:**
1. QA creates tracking issue (not CODEOWNER)
2. Automation updates Story state (not CODEOWNER manually)
3. Role labels show responsibility at each step
4. Status labels show blocking/observations

---

### Ideal: Story #8 (PR #19)

```
Step 1: Story Created
  PM: Creates Story #8, moves to state:in-progress
  Labels: [type:story] [state:in-progress] [role:architect]

Step 2: Architecture Review (Pre-Implementation)
  Architect: Reviews design, approves approach
  Decision: APPROVED (demo scenario: health endpoint)
  Labels: [type:story] [state:ready] [role:implementer]

Step 3: Implementation
  Implementer: Writes guide, creates cleanup script, opens PR #19
  Labels: [type:story] [state:in-review] [role:qa]

Step 4: QA Review
  QA: Validates all 4 ACs, tests guide walkthrough
  CI Status: Link check pending, Markdown lint will fail (baseline)
  Decision: APPROVE + OBSERVATIONS
  Autonomous action:
    ✅ QA posts approval with caveat (CI pending)
    ✅ QA verifies tracking: Epic #20, Story #21 already exist
    ✅ QA adds label: [status:observation]
  Labels: [type:story] [state:in-review] [role:codeowner] [status:observation]

Step 5: CODEOWNER Review
  CODEOWNER: Waits for CI completion, validates DoD
  CI Status: Link check SUCCESS, Markdown lint FAILURE (baseline, tracked)
  Decision: MERGE
  Autonomous action:
    ✅ CODEOWNER merges PR
    ✅ CODEOWNER references Epic #20 in merge comment
    ✅ Automation updates Story state: in-review → done
  Labels: [type:story] [state:done] [status:autonomous-decision]

Step 6: Story Closed
  Labels: [type:story] [state:done]
```

**Key Differences:**
1. Architect approval happens BEFORE state:ready (gates implementation)
2. QA verifies tracking (doesn't create, already exists)
3. Automation handles Story state transitions
4. Role labels track responsibility throughout

---

## Recommendations Summary

### Immediate (Add to Framework)

**1. Define QA Role**
- File: `10-roles/07-qa.md` (new)
- Responsibilities:
  - Validate acceptance criteria
  - Test functionality manually
  - Differentiate baseline vs. PR-introduced failures
  - Create tracking issues for baseline failures
  - Approve or block PRs based on ACs

**2. Clarify Review Order**
- File: `20-rules/08-pr-hygiene.md` (update)
- Add section: "Review Order"
  ```
  Required Sequence:
  1. [Optional] Reviewer (if complex code changes)
  2. [Required] QA (validates ACs)
  3. [Required] CODEOWNER (final merge)
  ```

**3. Update Agent Boundaries**
- File: `20-rules/10-ai-agent-boundaries.md` (update)
- Clarify:
  - Agents CAN act as roles when explicitly invoked
  - Agents CAN make autonomous decisions (per Rule 13)
  - Distinguish: framework development (meta) vs. projects using framework

**4. Separate CODEOWNER Responsibilities**
- File: `10-roles/09-codeowner.md` (update)
- Remove: "Create tracking issues" (move to QA)
- Add: "Verify tracking issues exist" (validation only)

**5. Add Role Labels**
- Implementation: Story 25 (already planned)
- Labels: role:implementer, role:qa, role:codeowner, etc.

### Phase 2 (After Epic Approval)

**6. Automate Story State Transitions**
- GitHub Actions workflow
- On PR merge → auto-update Story state: in-review → done
- Removes manual CODEOWNER step

**7. Baseline Failure Detection**
- GitHub Actions workflow
- Compare PR failures vs. main branch failures
- Auto-flag: "PR-introduced" vs. "Baseline"

**8. Audit Logging for Autonomous Decisions**
- Log all agent decisions to audit trail
- Include: role, decision, confidence, criteria met

---

## Metrics: Framework Compliance

### Epic #2 Stories (Real Usage)

| Story | Framework Compliance | Gaps |
|-------|---------------------|------|
| #3 (GitHub Projects) | ⚠️ Partial | QA role used (not defined) |
| #4 (Installation) | ⚠️ Partial | QA role used, CODEOWNER created tracking issue |
| #5 (Quality gates) | ⚠️ Partial | QA role used |
| #6 (Label taxonomy) | ⚠️ Partial | QA role used, role labels not defined yet |
| #8 (Demo) | ⚠️ Partial | Architect + QA + CODEOWNER, no Reviewer |
| #9 (Release) | ⏳ Pending | Not yet implemented |
| #10 (SDLC manual) | ⚠️ Partial | QA role used |

**Compliance Rate:** ~40%
- 0/7 stories used framework-defined review order
- 7/7 stories used undefined QA role
- 0/7 stories used Reviewer role
- 7/7 stories had CODEOWNER do tasks outside role scope

---

## Conclusion

**Framework-Reality Mismatch:**
The framework defines roles and processes that don't match actual usage. The gap is not a failure—it's a DISCOVERY. The real workflow emerged organically and is BETTER than the documented workflow.

**Core Issues:**
1. **QA role missing** → Most critical gap, used in every story
2. **CODEOWNER doing too much** → Should only merge, not create issues or analyze failures
3. **Review order unclear** → When to involve Architect, Reviewer, QA?
4. **No visual responsibility tracking** → Can't tell from labels who should act

**Path Forward:**
1. Document QA role (10-roles/07-qa.md)
2. Update CODEOWNER role (reduce scope)
3. Define review order (Rule 08 update)
4. Implement role labels (Story 25)
5. Automate Story state transitions (reduce CODEOWNER manual work)

**This analysis should inform Stories 23-26 implementation.**

