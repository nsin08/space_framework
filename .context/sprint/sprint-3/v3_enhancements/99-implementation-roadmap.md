# 99: Implementation Roadmap - Stories & Epic

**Purpose:** Clear path from discussion (.context/) → implementation (Story) → published (60-examples/)  
**Status:** Ready for PO review & approval

---

## Stories to Create

### Story 23: QA Decision Framework

**Title:** Implement QA decision matrix (autonomous approval/blocking rules)

**Input:**
- `.context/v3_enhancements/01-decision-matrices.md` (Section 1.1)

**Output:**
- `60-examples/17-qa-decision-matrix.md` (new file)
- Update: `60-examples/00-index.md` (add link)
- Update: `10-roles/06-reviewer.md` (reference new matrix)

**Acceptance Criteria:**
- [ ] **AC1:** QA decision tree fully documented (BLOCK, APPROVE, OBSERVE, etc.)
- [ ] **AC2:** Real scenario examples included (PR #15, #19)
- [ ] **AC3:** Confidence heuristics included (checklist-based scoring)
- [ ] **AC4:** All 5 QA decision paths documented with criteria
- [ ] **AC5:** Linked in 60-examples/00-index.md
- [ ] **AC6:** Referenced in 20-rules/13-agent-confidence-autonomy.md

**Estimate:** 3 points

**Dependencies:** None (can start immediately)

**Parent Epic:** [TBD - Role-Based Decision Frameworks]

---

### Story 24: CODEOWNER Decision Framework

**Title:** Implement CODEOWNER decision matrix (autonomous merge/blocking rules)

**Input:**
- `.context/v3_enhancements/01-decision-matrices.md` (Section 1.2)

**Output:**
- `60-examples/18-codeowner-decision-matrix.md` (new file)
- Update: `60-examples/00-index.md` (add link)
- Update: `10-roles/09-codeowner.md` (reference new matrix)

**Acceptance Criteria:**
- [ ] **AC1:** CODEOWNER decision tree fully documented
- [ ] **AC2:** Real scenario examples included (PR #15, #19)
- [ ] **AC3:** Confidence heuristics included (checklist-based scoring)
- [ ] **AC4:** All decision paths documented (MERGE, BLOCK, VERIFY, CREATE, etc.)
- [ ] **AC5:** Linked in 60-examples/00-index.md
- [ ] **AC6:** Referenced in 20-rules/13-agent-confidence-autonomy.md

**Estimate:** 3 points

**Dependencies:** None (can start immediately, or after Story 23)

**Parent Epic:** [TBD - Role-Based Decision Frameworks]

---

### Story 25: Role-Based Labels & Configuration

**Title:** Implement GitHub role-based label taxonomy

**Input:**
- `.context/v3_enhancements/02-role-based-tags.md` (Sections 2.1-2.2)

**Output:**
- GitHub labels created (8 role + 3 status labels)
- `60-examples/19-role-based-labels-guide.md` (new file)
- Update: `60-examples/00-index.md` (add link)
- Update: `20-rules/12-label-taxonomy.md` (add role labels)

**Acceptance Criteria:**
- [ ] **AC1:** All 8 role labels created in GitHub (implementer, qa, codeowner, reviewer, architect, po, pm, blocked)
- [ ] **AC2:** All 3 status labels created (observation, autonomous-decision, blocker-resolved)
- [ ] **AC3:** Label colors assigned per spec (green, orange, blue, yellow, purple, white, etc.)
- [ ] **AC4:** Label descriptions clear and actionable
- [ ] **AC5:** Usage guide documented in 60-examples/19
- [ ] **AC6:** Label lifecycle examples included
- [ ] **AC7:** Indexed in 60-examples/00-index.md

**Estimate:** 2 points

**Dependencies:** None (can start immediately)

**Parent Epic:** [TBD - Role-Based Decision Frameworks]

---

### Story 26: Document Maturity Model

**Title:** Document & publish maturity model (DRAFT → PUBLISHED lifecycle)

**Input:**
- `.context/v3_enhancements/03-document-maturity-model.md` (full)

**Output:**
- `90-guides/09-document-maturity-model.md` (new file)
- Update: `90-guides/00-index.md` (add link)
- Update: `.context/README.md` or create `.context/INSTRUCTIONS.md` (reference)

**Acceptance Criteria:**
- [ ] **AC1:** 4 maturity stages fully documented (DRAFT, PROPOSED, PUBLISHED, DEPRECATED)
- [ ] **AC2:** File organization examples shown for each stage
- [ ] **AC3:** Progression workflow documented (visual diagram)
- [ ] **AC4:** Linking strategy examples included (DO/DON'T)
- [ ] **AC5:** Indexing approach documented
- [ ] **AC6:** Validation checklists included (before moving stages)
- [ ] **AC7:** Indexed in 90-guides/00-index.md

**Estimate:** 2 points

**Dependencies:** None (can start immediately)

**Parent Epic:** [TBD - Role-Based Decision Frameworks]

---

## Epic Structure

### Epic: Role-Based Decision Frameworks

**Title:** Role-Based Decision Frameworks  
**Parent:** Backlog (or attach to existing "Framework Enhancement" epic if applicable)  
**Status:** `state:approved` (ready for implementation)

**Overview:**
Automate role-based decisions (approve, block, merge) to reduce user friction and enable autonomous agent action. Three interconnected components: decision matrices, role labels, and document maturity model.

**Problem Statement:**
Current workflow requires user confirmation for decisions agents could make autonomously (e.g., "What's next in epic?" → "Do you want me to pick #9?" instead of just acting). Gaps include:
1. No clear decision criteria for QA/CODEOWNER reviews
2. No visual indicator of who is responsible NOW
3. No structured approach to document lifecycle (keeps discussions in issues)

**Stories:**
- [ ] Story 23: QA Decision Framework (3 pts)
- [ ] Story 24: CODEOWNER Decision Framework (3 pts)
- [ ] Story 25: Role-Based Labels & Configuration (2 pts)
- [ ] Story 26: Document Maturity Model (2 pts)

**Total Estimate:** 10 points

**Success Criteria:**
- [x] QA decisions automated with confidence heuristics
- [x] CODEOWNER decisions automated with autonomous actions
- [x] GitHub labels show role responsibility visually
- [x] Document lifecycle clear (DRAFT → PUBLISHED progression)
- [x] Real examples validate all decision paths
- [x] No contradictions with existing rules (Rule 01, 06, 10, 13)

**Timeline:**
- Start: [PO approval date]
- Target: 2 weeks (1 week per 5 pts)
- Completion: [+14 days from start]

**Related Work:**
- Links to: Story #22 (Agent autonomous action rules)
- Links to: Epic #20 (Technical Debt - markdown lint)
- Depends on: None (can start immediately)

**Non-Goals:**
- Implementing GitHub Actions automation (future work)
- Changing existing role definitions (Rule 10 stable)
- Refactoring state machine (Rule 01 stable)

---

## Known Gaps & Future Work

```
❓ Gap 1: GitHub Actions Automation
   Description: Auto-add/remove role labels based on PR state changes
   Effort: ~5-8 points (separate epic)
   Blocked By: Story 25 (need labels defined first)
   Timeline: Phase 2

❓ Gap 2: Audit Logging for Autonomous Decisions
   Description: Log all agent autonomous actions + decision criteria
   Effort: ~5 points (may require new GitHub Actions workflow)
   Blocked By: None
   Timeline: Phase 2

❓ Gap 3: PM/PO Decision Matrices
   Description: Not yet documented (only QA + CODEOWNER done)
   Effort: ~3 points per role
   Blocked By: None
   Timeline: Phase 3

❓ Gap 4: Role Conflict Resolution
   Description: What if one person is QA + CODEOWNER? Policy needed.
   Decision Needed: From PO
   Timeline: Phase 1 (needs answer before Story 25)

❓ Gap 5: Escalation Policy
   Description: When agent should ask user (unavailable for hours)
   Decision Needed: From PO
   Timeline: Phase 1 (needs answer before Story 23)

❓ Gap 6: Label Auto-Assignment
   Description: Should GitHub Actions auto-add labels, or manual?
   Decision Needed: From PO (design/philosophy choice)
   Timeline: Phase 1 (before Story 25 implementation)
```

---

## Questions for Product Owner

```
Q1: Role Conflicts
    When one person has multiple roles (e.g., developer = QA = CODEOWNER),
    should we:
    A) Use single label showing current role?
    B) Use multiple labels showing all roles?
    C) Prevent same person from multiple roles (policy)?
    
Q2: Label Auto-Assignment
    Should GitHub Actions automatically add/remove role labels based on
    PR state, or keep assignment manual (human-driven)?
    
Q3: Escalation Timeout
    If agent needs to ask user and user unavailable for 12+ hours,
    should agent:
    A) Wait indefinitely?
    B) Escalate to PM?
    C) Escalate to CODEOWNER?
    D) Auto-proceed with lower confidence?
    
Q4: Confidence Thresholds
    Should HIGH confidence threshold be 80%, 85%, 90%?
    (Affects how often agents ask vs. act autonomously)
    
Q5: Audit Trail
    Should status:autonomous-decision label auto-create audit log entry,
    or keep as voluntary annotation?
    
Q6: Priority
    Should Stories 23-26 be done in parallel or sequential?
    (Suggests Story 23+24 in parallel, Story 25 after, Story 26 independent)
```

---

## Validation Checklist

**Before Creating Epic:**
- [x] All 3 components documented (matrices, labels, maturity)
- [x] Based on real scenarios (PR #15, #19)
- [x] Confidence heuristics realistic (checklist-based, not fake ML)
- [x] No contradictions with existing rules (Rule 01, 06, 10)
- [x] Implementation roadmap clear (4 stories)
- [x] Estimate provided (10 points)

**Before Assigning Story 23:**
- [ ] PO approves epic structure
- [ ] Q1 answered (role conflicts)
- [ ] Q3 answered (escalation policy)
- [ ] Q4 answered (confidence threshold)

**Before Assigning Story 25:**
- [ ] Q2 answered (label auto-assignment)
- [ ] Q6 answered (parallel vs. sequential)

---

## Next Steps

1. **PO Reviews** (2026-01-04)
   - Review all 3 components in `.context/v3_enhancements/`
   - Answer Q1-Q6 (add answers to this roadmap)

2. **Create Epic** (2026-01-05)
   - Create GitHub issue for Epic
   - Link to `.context/v3_enhancements/` for discussion

3. **Create Stories** (2026-01-05)
   - Create 4 Stories (23-26)
   - Parent: new Epic
   - All labeled: `state:ready`

4. **Assign Stories** (2026-01-06)
   - PM assigns Story 23+24 to implementers
   - Story 25 assigned after (depends on labels being clear)
   - Story 26 independent (can assign anytime)

5. **Implementation** (2026-01-07 onwards)
   - Implementers work through Stories
   - QA validates against real scenarios
   - CODEOWNER reviews before publication

---

## Status

✅ **READY FOR PO APPROVAL**

All components documented, implementation roadmap clear, ready to create Epic + Stories upon PO sign-off.

