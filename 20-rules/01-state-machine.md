# Rule 01: State Machine

**Purpose:** Define the mandatory workflow states. NO state skipping allowed.

**Enforcement:** GitHub Actions (70-enforcement/01-enforce-state-machine.yml)

---

## Summary

All work flows through defined states. Every transition is enforced.

## State Flow (ENFORCED)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         WORKFLOW STATE MACHINE                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  Idea ───► Approved ───► Ready ───► In Progress ───► In Review ───► Done ───► Released
│   │        │            │            │               │             │          │
│   │        │            │            │               │             │          │
│   │    Client/PO/   Architect      PM            IC           Reviewer   CODEOWNER  DevOps
│   │    EM/Arch      validates    assigns       opens PR      approves    merges    deploys
│   │    approves                                                                      │
│   └─────► Rejected (terminal)                                                          │
│                                                                                         │
│   Alternative paths:                                                                    │
│   • Blocked (any state can be blocked, then unblocked)                                 │
│   • On Hold (PM pauses work)                                                           │
│   • Rework (In Review → In Progress for changes)                                       │
│                                                                                         │
└───────────────────────────────────────────────────────────────────────────────────┘
```

## State Definitions

| State           | Label               | Owner        | Entry Criteria               | Exit Criteria                     |
| --------------- | ------------------- | ------------ | ---------------------------- | --------------------------------- |
| **Idea**        | `state:idea`        | Client/PO/EM | Idea template complete       | Stakeholder approval OR rejection |
| **Approved**    | `state:approved`    | PO/Arch      | Stakeholder labeled approved | Architect validates feasibility   |
| **Ready**       | `state:ready`       | PM           | DoR 100% satisfied           | PM assigns IC                     |
| **In Progress** | `state:in-progress` | IC           | IC assigned, accepts         | PR opened with valid link         |
| **In Review**   | `state:in-review`   | Reviewer     | PR links to Story            | All reviews approved, CI green    |
| **Done**        | `state:done`        | CODEOWNER    | CODEOWNER merged             | Release authorized                |
| **Released**    | `state:released`    | DevOps       | Deployed + verified          | N/A (terminal)                    |

## Transition Rules

### Rule 1: Forward Flow Only

Items move forward through states. Skipping is BLOCKED.

```
✅ ALLOWED: Idea → Approved → Ready → In Progress
❌ BLOCKED: Idea → In Progress (skipped Approved, Ready)
❌ BLOCKED: Ready → Done (skipped In Progress, In Review)
```

### Rule 2: Gate Required

Every transition requires entry criteria satisfaction.

```
✅ ALLOWED: Ready → In Progress (IC assigned, DoR satisfied)
❌ BLOCKED: Ready → In Progress (no IC assigned)
```

### Rule 3: Backward Allowed for Rework

Items can move backward for legitimate rework.

```
✅ ALLOWED: In Review → In Progress (changes requested)
✅ ALLOWED: Approved → Idea (requirements need revision)
```

### Rule 4: Role Authorization

Only authorized roles can trigger transitions.

| Transition              | Authorized Role              |
| ----------------------- | ---------------------------- |
| Idea → Approved         | Client, PO, EM, or Architect |
| Approved → Ready        | Architect                    |
| Ready → In Progress     | PM (via assignment)          |
| In Progress → In Review | IC (via PR open)             |
| In Review → Done        | CODEOWNER (via merge)        |
| Done → Released         | DevOps                       |

## Labels

```
state:idea
state:approved
state:ready
state:in-progress
state:in-review
state:done
state:released
state:rejected
state:blocked
state:on-hold
```

## Enforcement

See: `70-enforcement/01-enforce-state-machine.yml`

```yaml
# Blocks unauthorized state transitions
# Validates entry criteria before allowing transition
# Logs all transitions for audit trail
```

## Exceptions

| Exception | When                 | Process                                               |
| --------- | -------------------- | ----------------------------------------------------- |
| Hotfix    | Production emergency | Fast-track with 2-lead approval, post-incident review |
| Chore     | Docs-only changes    | Can skip Approved (still needs Ready)                 |

---

**Rule ID:** 01-STATE-MACHINE  
**Severity:** MANDATORY  
**Navigation:** [Rules Index](00-index.md) | [↑ Framework Home](../README.md)
