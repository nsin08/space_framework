# 01: Decision Matrices - QA & CODEOWNER

**Purpose:** Automated decision criteria for QA review and CODEOWNER merge approval  
**From Thread:** Real scenarios from PR #15 (link check failure) and PR #19 (baseline lint failures)

---

## QA Role - Decision Matrix

### Overview

```
┌──────────────────────────────┐
│   QA Review Initiated        │
└──────────┬───────────────────┘
           │
           ↓
    All ACs Met?
    ├── NO → BLOCK + RETURN TO DEV
    │         Confidence: HIGH (95/100)
    │         Criteria: 5/5
    │         Actions:
    │           • Post blocker comment
    │           • Change state: in-review → in-progress
    │           • Assign to developer
    │
    └── YES → Check CI/Test Results
              ├── FAILED + PR introduced → BLOCK + RETURN
              │   Confidence: HIGH (95/100)
              │   Criteria: 6/6
              │   Actions:
              │     • Identify failures in PR diff
              │     • Post blocker with root cause
              │     • Reassign to developer
              │
              ├── FAILED + Baseline → APPROVE + OBSERVATIONS
              │   Confidence: HIGH (90/100)
              │   Criteria: 7/7
              │   Actions:
              │     • Approve PR
              │     • Post observations (non-blocking)
              │     • Verify tracking issue exists (Epic + Story)
              │     • Hand to CODEOWNER
              │
              ├── PENDING → APPROVE WITH CAVEAT
              │   Confidence: MEDIUM (75/100)
              │   Criteria: 5/7 (CI unknown)
              │   Actions:
              │     • Approve with caveat comment
              │     • Note CI pending for CODEOWNER
              │     • Flag if likely to fail (based on change type)
              │
              └── PASSED → APPROVE
                  Confidence: HIGH (98/100)
                  Criteria: 8/8
                  Actions:
                    • Full approval
                    • Hand to CODEOWNER
```

### Decision Checklist - BLOCK + RETURN

**Scenario:** One or more acceptance criteria not met or failed

**Criteria to Check:**
- [ ] AC1 missing or failed
- [ ] AC2 missing or failed
- [ ] AC3 missing or failed
- [ ] AC4 missing or failed
- [ ] Blocker is PR-introduced (not baseline)
- [ ] Fix is clear and achievable

**If ALL checked:** → BLOCK + RETURN

**Autonomous Actions:**
1. Post blocker comment with specific AC that failed
2. Change PR state: `in-review` → `in-progress` (via label)
3. Reassign to developer

**Heuristic Confidence Calculation:**
```
Criteria Checklist:
  ✅ All ACs validated
  ✅ Failure(s) identified
  ✅ Failure is PR-introduced (not baseline)
  ✅ Fix path clear
  ✅ Risk assessment: LOW

Score: 5/5 critical criteria = 95/100 → HIGH confidence
```

---

### Decision Checklist - BLOCK + RETURN (CI Failure - PR Introduced)

**Scenario:** CI fails AND failure is in PR-modified files

**Criteria to Check:**
- [ ] Test/CI failure detected
- [ ] Failure source identified (which CI check?)
- [ ] Failure in file(s) modified by PR
- [ ] Failure NOT present in baseline (not pre-existing)
- [ ] Failure violates acceptance criteria
- [ ] Developer can fix

**Example from PR #15:**
```
Link check FAILED: https://github.com/myorg/auth-service → 404
  ✅ Failure detected
  ✅ Source: lychee link checker
  ✅ File: 90-guides/04-project-initialization.md (PR-modified)
  ✅ Not baseline (checked main branch)
  ✅ Example URL in documentation (violates AC: "valid examples")
  ✅ Fix: Wrap in backticks (easy for dev)

→ BLOCK + RETURN
```

**Autonomous Actions:**
1. Post blocker with specific error details
2. Explain how to reproduce locally
3. Reassign to developer

**Heuristic Confidence Calculation:**
```
Score: 6/6 criteria = 95/100 → HIGH confidence
```

---

### Decision Checklist - APPROVE + OBSERVATIONS

**Scenario:** All ACs met BUT non-blocking baseline issues detected

**Criteria to Check:**
- [x] All ACs validated
- [x] CI status: PENDING or PASSED
- [x] If failures exist: are they baseline (pre-existing)?
- [x] Baseline failures already tracked (Epic + Story exist)?
- [x] Observations documented clearly
- [x] Risk: LOW
- [x] Ready for CODEOWNER

**Example from PR #19:**
```
All 4 ACs met ✅
  • Guide written ✅
  • Evidence embedded ✅
  • Cleanup script provided ✅
  • Indexed ✅

CI Status: Pending (link check likely to pass, markdown lint will fail)
  • Markdown failures exist in new guide (~30 errors)
  • But 400+ baseline errors already exist
  • Epic #20 + Story #21 created to track
  • Non-blocking ✅

→ APPROVE + OBSERVATIONS
```

**Autonomous Actions:**
1. Post approval comment
2. Add observations: "CI markdown lint will show failures, but these are baseline (tracked in Epic #20)"
3. Add label: `status:observation`
4. Hand to CODEOWNER

**Heuristic Confidence Calculation:**
```
Score: 7/7 criteria = 90/100 → HIGH confidence
```

---

### Decision Checklist - APPROVE WITH CAVEAT

**Scenario:** All ACs met BUT CI status is PENDING (unknown)

**Criteria to Check:**
- [x] All ACs validated
- [x] CI status: PENDING (not yet complete)
- [x] Likely to pass? (based on change type)
- [x] Risk: LOW (no risky changes)
- [x] Note for CODEOWNER

**Example:**
```
All ACs met ✅
CI Status: PENDING (still running link checks)
  • Changes: Documentation only
  • Likely outcome: Link check pass, markdown lint fail (baseline)
  • Risk: LOW

→ APPROVE WITH CAVEAT (note: "CI pending, likely to show baseline failures")
```

**Autonomous Actions:**
1. Post approval with caveat
2. Flag if change type suggests higher risk
3. Note expected CI outcomes for CODEOWNER

**Heuristic Confidence Calculation:**
```
Score: 5/7 criteria (CI unknown) = 75/100 → MEDIUM confidence
```

---

### Decision Checklist - APPROVE

**Scenario:** All ACs met AND CI fully passed

**Criteria to Check:**
- [x] All ACs validated
- [x] CI: ALL CHECKS PASSED
- [x] No blocking failures
- [x] No observations needed
- [x] Risk: NONE

**Example:**
```
All 4 ACs met ✅
CI Status: PASSED ✅
  • Link check: SUCCESS
  • Markdown lint: N/A (no markdown changes)
  • No observations

→ APPROVE
```

**Autonomous Actions:**
1. Post full approval
2. Hand to CODEOWNER (no caveats)

**Heuristic Confidence Calculation:**
```
Score: 8/8 criteria = 98/100 → HIGH confidence
```

---

## CODEOWNER Role - Decision Matrix

### Overview

```
┌──────────────────────────────┐
│   CODEOWNER Review Initiated │
└──────────┬───────────────────┘
           │
           ↓
    QA Approved?
    ├── NO → CANNOT PROCEED
    │         Confidence: HIGH (98/100)
    │         Criteria: 2/2
    │         Actions:
    │           • Block merge
    │           • Return to QA/dev
    │
    └── YES → Check Critical CI Gates
              ├── Security/Build/Tests FAILED → BLOCK + RETURN
              │   Confidence: HIGH (95/100)
              │   Criteria: 6/6
              │   Actions:
              │     • Identify blocking failure
              │     • Post blocker with severity
              │     • Return to developer
              │
              ├── Non-Critical (Lint/Format) FAILED
              │   Confidence: HIGH (95/100)
              │   Criteria: 5/5
              │
              │   Is Baseline (pre-existing)?
              │   ├── NO → BLOCK + RETURN
              │   │        Actions:
              │   │          • Return PR to dev
              │   │          • Fix introduced failure
              │   │
              │   └── YES → Check if Tracked
              │             ├── YES (Issue exists)
              │             │    → MERGE + VERIFY
              │             │      Confidence: HIGH (98/100)
              │             │      Criteria: 8/8
              │             │      Actions:
              │             │        • Verify Epic/Story exists
              │             │        • Add PR reference to issue
              │             │        • Merge PR
              │             │        • Update Story state
              │             │
              │             └── NO (Issue NOT tracked)
              │                  → MERGE + CREATE ISSUE
              │                    Confidence: HIGH (92/100)
              │                    Criteria: 8/8
              │                    Actions:
              │                      • Create backlog Epic
              │                      • Create Story to fix
              │                      • Merge PR
              │                      • Link PR to new Story
              │
              └── All CI PASSED → Check DoD
                                  ├── INCOMPLETE
                                  │    Confidence: LOW (60/100)
                                  │    Actions:
                                  │      • Ask user for clarification
                                  │      • Do not proceed autonomously
                                  │
                                  └── COMPLETE
                                      Confidence: HIGH (98/100)
                                      Criteria: 8/8
                                      Actions:
                                        • Squash merge
                                        • Update Story state → done
```

### Decision Checklist - CANNOT PROCEED

**Scenario:** QA has NOT approved

**Criteria to Check:**
- [ ] QA approval status: APPROVED?
- [ ] If NO: What's the blocker?

**If QA not approved:** → CANNOT PROCEED

**Actions:**
1. Block merge
2. Return to QA/dev with note: "QA approval required before merge"

**Heuristic Confidence Calculation:**
```
Score: 2/2 criteria = 98/100 → HIGH confidence
```

---

### Decision Checklist - BLOCK + RETURN (Critical CI Failure)

**Scenario:** QA approved BUT critical CI gate failed

**Criteria to Check:**
- [x] QA approved
- [ ] Security checks: PASSED?
- [ ] Build checks: PASSED?
- [ ] Unit tests: PASSED?
- [ ] If ANY failed: Is failure PR-introduced?
- [ ] Can developer fix?

**Example (Hypothetical):**
```
QA: APPROVED ✅
CI Status:
  • Security check: FAILED (dependency vulnerability)
  • Build: N/A
  • Tests: N/A

Failure Analysis:
  ✅ Failure detected
  ✅ New dependency added by PR (introduced)
  ✅ Vulnerability must be fixed before merge
  ✅ Developer can upgrade dependency

→ BLOCK + RETURN
```

**Autonomous Actions:**
1. Post blocker with severity: CRITICAL
2. Link to security report
3. Return to developer

**Heuristic Confidence Calculation:**
```
Score: 6/6 criteria = 95/100 → HIGH confidence
```

---

### Decision Checklist - MERGE + VERIFY (Baseline Failure, Already Tracked)

**Scenario:** QA approved AND CI non-critical failure is baseline AND tracking issue exists

**Criteria to Check:**
- [x] QA approved
- [x] CI critical gates: PASSED
- [x] Non-critical gate failed: YES
- [x] Failure is baseline (not PR-introduced): YES
- [x] Tracking issue exists (Epic + Story): YES
- [x] PR properly references tracking issue: YES
- [x] DoD checklist: 9/9 complete
- [x] Risk: NONE

**Example from PR #19:**
```
QA: APPROVED ✅
CI Status:
  • Link check: SUCCESS ✅
  • Markdown lint: FAILURE (400+ errors, 30 new guide additions)

Failure Analysis:
  ✅ Non-critical failure (formatting)
  ✅ New files contribute ~30 errors (expected for new 266-line guide)
  ✅ Baseline failures: 400+ (pre-existing, not PR-introduced)
  ✅ Tracking: Epic #20, Story #21 created
  ✅ DoD: 9/9 complete

→ MERGE + VERIFY
```

**Autonomous Actions:**
1. Verify tracking issue exists and is linked
2. Add comment: "Merging per Rule XX (baseline failures tracked separately in Epic #20)"
3. Squash merge
4. Update Story state: `in-review` → `done`

**Heuristic Confidence Calculation:**
```
Score: 8/8 criteria = 98/100 → HIGH confidence
```

---

### Decision Checklist - MERGE + CREATE ISSUE (Baseline Failure, NOT Tracked)

**Scenario:** QA approved AND CI failure is baseline BUT no tracking issue exists

**Criteria to Check:**
- [x] QA approved
- [x] CI critical gates: PASSED
- [x] Non-critical gate failed: YES
- [x] Failure is baseline: YES
- [x] Tracking issue exists: NO ❌
- [ ] Need to create Epic + Story
- [x] DoD checklist: 9/9 complete

**Autonomous Actions:**
1. Create Epic: "Technical Debt - [Issue Category]"
2. Create Story: "Fix [Specific Issue]"
3. Link both to PR comment
4. Add comment: "Merging + creating tracking issue for baseline failures"
5. Squash merge
6. Update Story state: `in-review` → `done`

**Heuristic Confidence Calculation:**
```
Score: 8/8 criteria (with epic/story creation) = 92/100 → HIGH confidence
(Slightly lower than VERIFY because epic creation is new, but still autonomous)
```

---

### Decision Checklist - ASK USER (Incomplete DoD)

**Scenario:** All CI passed BUT DoD checklist incomplete

**Criteria to Check:**
- [x] QA approved
- [x] CI: ALL PASSED
- [x] DoD checklist: 9/9 complete?
- [ ] If incomplete: Which items missing?

**If DoD incomplete:** → ASK USER (DO NOT PROCEED AUTONOMOUSLY)

**Actions:**
1. Post comment: "DoD checklist incomplete. Awaiting clarification on items: [list]"
2. Do NOT merge
3. Return to developer or PM

**Heuristic Confidence Calculation:**
```
Score: <5/7 criteria (uncertainty) = 60/100 → LOW confidence
```

---

### Decision Checklist - MERGE (Everything Passed)

**Scenario:** QA approved AND all CI passed AND DoD complete

**Criteria to Check:**
- [x] QA approved
- [x] CI: ALL PASSED
- [x] DoD checklist: 9/9 complete
- [x] Risk: NONE
- [x] Story properly linked
- [x] Precedent exists (consistent decision)
- [x] Confidence: HIGH

**Example (Hypothetical - Perfect PR):**
```
QA: APPROVED ✅
CI Status: ALL PASSED ✅
  • Link check: SUCCESS
  • Markdown lint: SUCCESS (or N/A)
  • Security: SUCCESS
  • Build: SUCCESS

DoD: 9/9 complete ✅
Risk: NONE
Story #X properly linked in PR

→ MERGE
```

**Autonomous Actions:**
1. Squash merge
2. Update Story state: `in-review` → `done`
3. Post merge comment with summary

**Heuristic Confidence Calculation:**
```
Score: 8/8 criteria = 98/100 → HIGH confidence
```

---

## Decision Matrix Summary

| Scenario | Role | Decision | Confidence | Trigger |
|----------|------|----------|------------|---------|
| AC not met | QA | BLOCK + RETURN | HIGH (95) | 5/5 criteria |
| Test fails - PR introduced | QA | BLOCK + RETURN | HIGH (95) | 6/6 criteria |
| Test fails - baseline | QA | APPROVE + OBS | HIGH (90) | 7/7 criteria |
| CI pending | QA | APPROVE + CAVEAT | MED (75) | 5/7 criteria |
| CI passed, no issues | QA | APPROVE | HIGH (98) | 8/8 criteria |
| QA not approved | CODEOWNER | CANNOT PROCEED | HIGH (98) | 2/2 criteria |
| Security/Build fail | CODEOWNER | BLOCK + RETURN | HIGH (95) | 6/6 criteria |
| Non-critical fail + tracked | CODEOWNER | MERGE + VERIFY | HIGH (98) | 8/8 criteria |
| Non-critical fail + NOT tracked | CODEOWNER | MERGE + CREATE | HIGH (92) | 8/8 criteria |
| DoD incomplete | CODEOWNER | ASK USER | LOW (60) | <5/7 criteria |
| All gates pass | CODEOWNER | MERGE | HIGH (98) | 8/8 criteria |

---

## Key Insights from Thread

**PR #15 Scenario:**
- Link check failed → QA blocked + returned
- Developer fixed → QA approved + observations (baseline lint)
- CODEOWNER merged + created tracking issue

**PR #19 Scenario:**
- All ACs met → QA approved + observations (baseline lint tracked)
- CODEOWNER merged (verified Epic #20 exists)

**Pattern:** Baseline failures should NOT block PRs. Create tracking issues instead.

