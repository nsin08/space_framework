---
name: '📖 Story'
about: Implementable unit of work linked to an Epic
labels: ['type:story']
---

<!--
📋 WORKFLOW STATES:
This Story will flow through: Idea → Approved → Ready → In Progress → In Review → Done → Released

👥 KEY TRANSITIONS:
- Client/PO/EM/Architect → Adds `state:approved` to greenlight
- Architect → Validates feasibility, adds `state:ready`
- PM → Assigns IC when ready for development
- IC → Opens PR with "Closes #<id>" → Auto-transitions to `state:in-review`
- CODEOWNER → Merges PR → Auto-transitions to `state:done`
- DevOps → Deploys, adds `state:released`

See: 20-rules/13-github-workflow.md
-->

# 📖 Story: [Title]

Parent: #<!-- epic-id -->

## Description

<!-- What needs to be done? -->

## Acceptance Criteria

<!-- Specific, testable criteria. Each must be verifiable. -->

1. [ ]
2. [ ]
3. [ ]

## Success Criteria

<!-- How will we verify each acceptance criterion? -->

| Criterion   | Test Approach | Evidence Location |
| ----------- | ------------- | ----------------- |
| Criterion 1 |               |                   |
| Criterion 2 |               |                   |

## Non-Goals (Out of Scope)

<!-- What is explicitly NOT included in this story -->

-
-

## Technical Notes

<!-- Implementation hints, patterns to follow -->

## Dependencies

<!-- What must be done first? -->

- [ ] #<!-- blocking-issue --> - Description

## Test Approach

<!-- How will this be tested? -->

- Unit tests:
- Integration tests:
- Manual tests:

## Estimate

<!-- Story points or time -->

Points:

## Definition of Ready Checklist

- [ ] Clear title describes WHAT
- [ ] Problem/value statement present
- [ ] Acceptance criteria are specific and testable
- [ ] Non-goals explicitly stated
- [ ] Parent Epic linked
- [ ] Dependencies identified
- [ ] Test approach documented
- [ ] Estimate provided

---

**Next Step:** PM assigns IC, IC creates branch and starts work
