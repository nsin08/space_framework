# 02: Role-Based Tags - GitHub Label Taxonomy

**Purpose:** Visual indicator of current responsibility + status on GitHub  
**Why:** Show WHO is responsible NOW with color-coded labels on issue list

---

## Label Taxonomy

### 2.1 Primary Role Labels (Who is responsible NOW)

**role:implementer**
- Color: 🟢 Green
- Use: Issue assigned to developer, actively coding
- State: `state:in-progress` + `role:implementer`
- Example: Story #4 (developer implementing installer)
- Remove when: Task complete, ready for review

**role:qa**
- Color: 🟠 Orange
- Use: PR awaiting QA validation
- State: `state:in-review` + `role:qa`
- Example: PR #19 (awaiting QA test validation)
- Remove when: QA review complete, hand to next role

**role:codeowner**
- Color: 🔵 Blue
- Use: PR awaiting final merge decision
- State: `state:in-review` + `role:codeowner`
- Example: PR #15 (CODEOWNER reviewing after QA approval)
- Remove when: PR merged or blocked

**role:reviewer**
- Color: 🟡 Yellow
- Use: PR awaiting code/design review
- State: `state:in-review` + `role:reviewer`
- Example: Architecture review on complex PR
- Remove when: Reviewer approval given, move to next role

**role:architect**
- Color: 🟣 Purple
- Use: Issue needs architecture decision
- State: `state:in-progress` + `role:architect`
- Example: Story #8 (architect designing demo scenario)
- Remove when: Architecture approved, ready to implement

**role:po**
- Color: ⚪ White / ⚫ Black
- Use: Issue awaiting Product Owner decision
- State: `state:ready` + `role:po` (or other state)
- Example: Epic creation request, feature priority decision
- Remove when: PO decision made

**role:pm**
- Color: 🔶 Orange-Red
- Use: Issue awaiting Project Manager assignment
- State: `state:ready` + `role:pm`
- Example: Story priority determination, team assignment
- Remove when: PM assigns story to team

**role:blocked**
- Color: 🔴 Red
- Use: Issue/PR blocked (cannot proceed)
- Primary: Can be combined with other role (e.g., `role:blocked` + `role:qa`)
- Examples:
  - PR blocked by failing CI
  - Story blocked by dependency
  - Feature blocked by policy conflict
- Remove when: Blocker resolved

---

### 2.2 Secondary Status Labels (Context)

**status:observation**
- Color: ⚪ Light Gray
- Use: Issue has non-blocking observations
- Examples:
  - PR approved but markdown lint observations noted
  - Code works but could be refactored
- When to add: During approval, if issues are non-blocking
- When to remove: When observations are addressed, or issue done

**status:autonomous-decision**
- Color: 🟢 Bright Green
- Use: Agent made autonomous decision (no user confirmation)
- Examples:
  - CODEOWNER merged PR autonomously (PR #15, #19)
  - QA blocked PR autonomously
  - Agent created tracking issue autonomously
- When to add: After autonomous action taken
- When to remove: Optional (can stay for audit trail)

**status:blocker-resolved**
- Color: 🟢 Green
- Use: Previously blocked, now unblocked (waiting for next action)
- Example: PR was blocked by CI, developer fixed it, now awaiting re-review
- When to add: When blocker removed
- When to remove: When issue completed

---

## Label Usage Flow

### Story Lifecycle

```
Story Created
└─ Labels: [type:story] [state:ready] [role:pm]
            (PM will assign to implementer)

Story Assigned
└─ Labels: [type:story] [state:in-progress] [role:implementer]
            (Developer actively working)

Feature Branch Pushed
└─ Labels: [type:story] [state:in-progress] [role:implementer]
            (Same, still being developed)

PR Opened
└─ Labels: [type:story] [state:in-review] [role:qa]
            OR [role:reviewer] (if technical review needed first)
            (Awaiting review per review order: Technical → QA → CODEOWNER)

QA Review Complete
├─ Approved: [type:story] [state:in-review] [role:codeowner]
│             (CODEOWNER can now decide)
├─ Observations: [type:story] [state:in-review] [role:codeowner] [status:observation]
│                (Non-blocking, CODEOWNER makes merge call)
└─ Blocked: [type:story] [state:in-progress] [role:implementer] [role:blocked]
             (Return to dev, must fix)

CODEOWNER Review Complete
├─ Merged: [type:story] [state:done] [status:autonomous-decision]
│           (PR merged, issue complete)
└─ Blocked: [type:story] [state:in-progress] [role:implementer]
             (Return to dev, must address blocker)

Story Closed
└─ Labels: [type:story] [state:done]
            (Role labels removed, complete)
```

### PR Review Order (Typical Flow)

```
PR Created
  ↓
role:qa (QA validates acceptance criteria)
  ↓ (if QA approves)
role:codeowner (CODEOWNER makes merge decision)
  ↓ (if CODEOWNER merges)
state:done (PR merged)
```

**Alternative: Complex PR with Architecture Review**
```
PR Created
  ↓
role:reviewer (Technical/architecture review first)
  ↓ (if approved)
role:qa (QA validates acceptance criteria)
  ↓ (if QA approves)
role:codeowner (CODEOWNER makes merge decision)
  ↓ (if CODEOWNER merges)
state:done (PR merged)
```

---

## Label Configuration (GitHub)

### Label Names & Colors

Copy-paste for GitHub issue settings:

```
Name: role:implementer
Color: #28a745 (green)
Description: Developer actively working on story/task

Name: role:qa
Color: #fd7e14 (orange)
Description: Issue awaiting QA review/validation

Name: role:codeowner
Color: #0275d8 (blue)
Description: PR awaiting CODEOWNER merge decision

Name: role:reviewer
Color: #ffc107 (yellow)
Description: PR awaiting code/design reviewer

Name: role:architect
Color: #6f42c1 (purple)
Description: Issue needs architecture decision

Name: role:po
Color: #ffffff (white, border #000)
Description: Issue awaiting Product Owner decision

Name: role:pm
Color: #fd5901 (orange-red)
Description: Issue awaiting Project Manager assignment

Name: role:blocked
Color: #d9534f (red)
Description: Issue/PR is blocked, cannot proceed

Name: status:observation
Color: #e0e0e0 (light gray)
Description: Non-blocking observations, proceed with caution

Name: status:autonomous-decision
Color: #00d084 (bright green)
Description: Agent made autonomous decision per Rule 13

Name: status:blocker-resolved
Color: #28a745 (green)
Description: Blocker removed, awaiting next action
```

---

## Automation Framework (Future)

### Proposed GitHub Actions Rules

**When role labels added:**
```yaml
# On role:qa label added
  → Send notification to QA agents
  → Set review deadline (24h)
  → Add comment template: QA review checklist

# On role:codeowner label added
  → Send notification to CODEOWNER
  → Set merge deadline (12h from QA approval)
  → Add comment template: Merge criteria checklist

# On role:implementer label added
  → Send notification to developer
  → Set completion target (story estimate)
  → Add comment with Story description excerpt
```

**When role labels removed:**
```yaml
# On role:implementer removed + state:in-progress → state:in-review
  → Auto-add role:qa (if not blocked)
  → Update PR: "Ready for QA review"

# On role:qa removed
  → Check if blocked or approved
  → If approved: auto-add role:codeowner
  → If blocked: auto-add role:implementer + set label: role:blocked

# On role:codeowner removed
  → Check if merged or blocked
  → If merged: auto-update state:done, remove all role labels
  → If blocked: auto-add role:implementer + set label: role:blocked
```

**On status labels:**
```yaml
# On status:observation added + state:done
  → Auto-create backlog issue for observation
  → Link observation issue to original PR

# On status:autonomous-decision added
  → Log decision to audit trail
  → Reference decision rule (Rule 13)

# On status:blocker-resolved added
  → Auto-move to next review step (per review order)
```

---

## Linking Labels to Rules

| Label | Rule | Meaning |
|-------|------|---------|
| `role:implementer` | Rule 10 (AI boundaries) | Within implementer scope |
| `role:qa` | Rule 03 (DoD), 13 (autonomy) | QA validation required |
| `role:codeowner` | Rule 06 (merge-only) | Only CODEOWNER can merge |
| `status:autonomous-decision` | Rule 13 (autonomy) | Agent acted without confirmation |
| `role:blocked` | Rule 01 (state machine) | Cannot transition states |

---

## Usage Examples

### Example 1: Story #4 (Successful PR - No Blockers)

**Story Created:**
```
Labels: [type:story] [state:ready] [priority:high] [role:pm]
```

**Assigned to Dev:**
```
Labels: [type:story] [state:in-progress] [priority:high] [role:implementer]
```

**PR Opened:**
```
Labels: [type:story] [state:in-review] [priority:high] [role:qa]
PR #15 opened
```

**QA Review:**
```
Initial CI Check: FAILED (link check)
Labels: [type:story] [state:in-progress] [priority:high] [role:implementer] [role:blocked]
Comment: "Blocker: Link check failed. Example URL must be wrapped in backticks."

Dev Fixes:
Labels: [type:story] [state:in-review] [priority:high] [role:qa]
Comment: "Fixed link. Ready for QA re-check."

QA Approves:
Labels: [type:story] [state:in-review] [priority:high] [role:codeowner] [status:observation]
Comment: "AC validated. Observation: Markdown lint will fail (baseline, tracked in Epic #20)"
```

**CODEOWNER Merges:**
```
Labels: [type:story] [state:done] [priority:high] [status:autonomous-decision]
PR #15 merged (SHA: 8fd4943c310)
Comment: "Merged per Rule 06 + Rule 13. Baseline failures tracked in Story #21."
```

**Story Closed:**
```
Labels: [type:story] [state:done] [priority:high]
(All role labels removed)
```

---

### Example 2: Story #8 (Baseline Observations)

**PR Opened:**
```
Labels: [type:story] [state:in-review] [priority:high] [role:qa]
PR #19 opened
```

**QA Review:**
```
ACs all met ✅
CI Pending (link check likely to pass, markdown lint will fail - baseline)

Labels: [type:story] [state:in-review] [priority:high] [role:codeowner] [status:observation]
Comment: "AC validated. Observation: Baseline markdown lint failures (~30 in new guide, 400+ total). Tracked in Epic #20."
```

**CODEOWNER Merges:**
```
Labels: [type:story] [state:done] [priority:high] [status:autonomous-decision]
PR #19 merged (SHA: 8e57adee815)
Comment: "Merged per Rule 06 + Rule 13. Verified tracking: Epic #20, Story #21."
```

---

## FAQ

**Q: Can a PR have multiple role labels?**
A: No. A PR should have exactly ONE active role at a time (the role responsible NOW). When one role completes, remove their label and add the next role's label.

**Q: What if developer is also QA (same person)?**
A: Still use labels. The label shows the ROLE responsible, not the individual. If one person wears multiple hats, they change role labels as they switch responsibilities.

**Q: Should role labels be auto-added by GitHub Actions?**
A: Framework not yet defined. For now, manual label assignment (part of review workflow).

**Q: How long should status:autonomous-decision stay?**
A: Keep indefinitely for audit trail. Shows decision history.

**Q: Can we combine role labels (e.g., role:qa + role:reviewer)?**
A: No. Use review order instead. If technical review needed, add role:reviewer first, then role:qa.

