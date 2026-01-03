# SDLC Velocity (Without Compromising Governance)
## How governed autonomy can reduce cycle time and review latency

**Document Version:** 1.0.0  
**Date:** 2026-01-02  
**Author:** Product + Architecture  
**Status:** Approved  
**Audience:** Product / sales / diligence  
**Classification:** Confidential - Competitive Strategy  

---

## Strategic Context

> **Good governance can remove work, not add work, when it is embedded in the delivery system.**

This document explains how the GitHub-first, role-scoped, agentic workflow can improve delivery velocity while preserving (and in some cases strengthening) governance. It is written to be usable in a pilot plan and defensible in diligence conversations.

**Key idea:** The system is not "autonomous on authority". It can be highly automated on execution, while humans remain the approval and release authority at defined gates.

---

## 1. What We Are Claiming (and Not Claiming)

### 1.1 What we believe this can improve

| Outcome | Why it improves | Where it shows up |
|---|---|---|
| Shorter cycle time (Idea -> Release) | Less rework + fewer coordination loops + faster evidence | Lead time, cycle time, release cadence |
| Faster review turnaround (PR open -> merge) | Clearer requirements + routed approvals + fewer review rounds | PR review latency, number of review cycles |
| Lower "audit work" during delivery | Continuous evidence rather than end-of-quarter assembly | Audit prep hours, evidence completeness |
| Fewer production reversals | Stronger gates + traceability + consistent sign-off | Revert rate, incident rate, time-to-mitigate |

### 1.2 What we are not claiming

- "Fully autonomous development" (humans still approve gates, merges, and releases).
- "No process overhead" (there is an adoption cost; the goal is net time saved).
- "Compliance guaranteed" (the workflow can support compliance evidence, but audits and outcomes depend on implementation and scope).

---

## 2. Why Governance Can Increase Velocity

### 2.1 Less rework through clearer inputs (DoR/DoD)

When requirements are consistently structured (success criteria, non-goals, risks), teams spend less time in late-cycle clarification. In regulated environments, this also reduces the effort of proving "what was intended" vs "what was delivered".

**Mechanism:** Standard templates + required fields + state transition rules reduce ambiguity before work begins.

### 2.2 Less coordination overhead through enforced traceability

If every change is linked (Idea -> Epic -> Story -> PR -> Release), teams spend less time reconstructing context, especially during review, incident response, or audit.

**Mechanism:** Traceability is captured as part of normal work (links, labels, PR references) instead of a separate reporting activity.

### 2.3 Faster approvals through explicit ownership (CODEOWNERS + role gates)

Approvals are faster when (a) the right approvers are known and (b) the system routes work to them without negotiation.

**Mechanism:** CODEOWNERS and role gates make review and approval paths predictable and enforceable.

### 2.4 Continuous evidence, not end-of-cycle evidence

In many orgs, "audit readiness" becomes a release-tax (manual screenshots, spreadsheets, ticket archaeology). If evidence is generated continuously, releases require less preparation work.

**Mechanism:** Automation records state transitions, approvals, and change history as artifacts.

---

## 3. Governed Autonomy Model (Human-in-the-Loop)

### 3.1 A practical definition

This workflow aims for **semi-autonomous execution with enforced human approvals at defined gates**:
- AI and automation can draft, propose, validate, and assemble evidence.
- Humans decide and approve at gates (and remain accountable).

### 3.2 What can be automated (execution)

| Stage | Automation/agent can do | Human-in-the-loop typically does |
|---|---|---|
| Intake | Draft Ideas, clarify requirements, propose scope | Approve Idea and business intent |
| Planning | Draft Epics/Stories, propose estimates, identify risks | Accept scope, confirm priorities |
| Build | Create branches/PRs, run checks, propose fixes | Review changes and approve PRs |
| Release | Draft release notes, assemble evidence bundle | Approve release and accept risk |
| Audit response | Produce traceability reports, evidence exports | Answer judgment questions, confirm assertions |

### 3.3 What is intentionally not automated (authority)

- Merges to protected branches (CODEOWNER-controlled).
- Promotions to production (release approval gates).
- Exceptions and waivers (explicitly documented and approved).

### 3.4 Risk-based gates (recommended)

Velocity improves when gates match risk. A simple approach:
- **Low-risk changes** (docs, internal notes): lighter gates.
- **Medium-risk changes** (business logic): standard gates.
- **High-risk changes** (security, auth, payments, safety): stricter gates (e.g., security review required).

This preserves governance by increasing scrutiny where it matters, while avoiding unnecessary friction where it does not.

---

## 4. Organizational Benefits

### 4.1 Cost savings (where to look)

| Cost area | What changes | Why it can save money |
|---|---|---|
| Audit preparation | Evidence is generated continuously | Less manual assembly and backtracking |
| Engineering rework | Fewer late clarifications and reversals | Less churn and fewer "fix-forward" releases |
| Context switching | More work stays inside GitHub | Less time across Jira/Confluence/spreadsheets |
| Incident response | Better traceability + approvals history | Faster root-cause analysis and remediation |

### 4.2 Time to market, turnaround time (TAT), and what to measure

| Metric | Definition | What to instrument |
|---|---|---|
| Time to market | Idea approved -> first production release | State transitions + release events |
| TAT (review) | PR opened -> merge | PR timestamps + review events |
| TAT (approval) | Gate requested -> gate approved | Label/approval timestamps |
| Cycle time | Story started -> released | Issue state changes + releases |

### 4.3 A simple ROI worksheet (pilot-friendly)

This is intentionally a worksheet, not a promise. Use your baseline data from the pilot to fill the inputs.

| Input | Example (illustrative) | How to get it |
|---|---:|---|
| Releases per year | 24 | Release history |
| Audit prep hours per release (before) | 20 | Time tracking / interviews |
| Audit prep hours per release (after) | 6 | Pilot measurement |
| Loaded hourly cost (blended) | $150/hr | Finance estimate |
| Review TAT reduction (hours/week) | 10 | PR analytics |

**Rough annual savings formula (example structure):**
- Audit savings = (releases/year) * (hours before - hours after) * (loaded hourly cost)
- Execution savings (review/coordination) = (hours/week saved) * 52 * (loaded hourly cost)

---

## 5. Pilot: How to Prove It in One Project

### 5.1 Baseline (before enforcement)

Capture 2-4 weeks of baseline metrics:
- Lead time, cycle time, review latency (median and P90)
- Rework rate (reopened issues/PRs, revert frequency)
- Audit prep effort for one release (hours, people involved)

### 5.2 Rollout (reduce adoption shock)

Recommended sequence:
1. **Observe:** capture data; no blocking (educate via comments).
2. **Warn:** block only for missing critical fields; keep feedback actionable.
3. **Enforce:** full gating on protected branches and high-risk paths.

### 5.3 Evidence bundle (what "good" looks like)

At the end of the pilot, you should be able to produce:
- Traceability report (Idea -> PR -> Release)
- Approvals and role evidence (who approved what, when)
- Proof of branch protection and CODEOWNERS rules
- A simple KPI summary (baseline vs pilot period)

---

## 6. Use Cases

### 6.1 Starting a new project (greenfield)

**Goal:** Stand up a governed delivery system from day 0 without slowing initial delivery.

What this approach enables:
- Faster onboarding (one workflow, one place to work, consistent templates)
- Early governance (no later "retrofit" cost to add evidence and controls)
- Predictable releases (clear gates, clear ownership)

Suggested starting point:
- Start with the default workflow states and roles
- Enforce traceability and CODEOWNER merges early
- Add stricter gates only after the team has stable delivery rhythm

### 6.2 Existing projects (brownfield)

**Goal:** Improve delivery velocity and audit readiness without stopping delivery.

Adoption pattern that tends to work:
- Start with reporting (no enforcement), then tighten only the highest-risk paths
- Keep existing tools during transition (integrate rather than rip-and-replace)
- Gradually standardize templates and evidence expectations

Common quick wins:
- Consistent PR templates + required linking to issues
- Branch protection + CODEOWNERS normalization
- A single dashboard for cycle time and approval latency

---

## Related Docs

- Workflow mechanics and gates: [04-WORKFLOW-SPECIFICATION.md](04-WORKFLOW-SPECIFICATION.md)
- Roles and decision authority: [03-ROLES-AND-PERMISSIONS.md](03-ROLES-AND-PERMISSIONS.md)
- Metrics instrumentation: [07-BOARDS-AND-TRACKING.md](07-BOARDS-AND-TRACKING.md)
- Compliance mapping and evidence expectations: [08-COMPLIANCE-MAPPING.md](08-COMPLIANCE-MAPPING.md)
- Scenario walkthrough (incident response): [11-ZERO-DAY-INCIDENT-WORKFLOW.md](11-ZERO-DAY-INCIDENT-WORKFLOW.md)
- Acronyms and terms: [98-ACRONYM-TERM-GLOSSARY.md](98-ACRONYM-TERM-GLOSSARY.md)

---

**Previous Document:** [08-COMPLIANCE-MAPPING.md](08-COMPLIANCE-MAPPING.md)  
**Next Document:** [11-ZERO-DAY-INCIDENT-WORKFLOW.md](11-ZERO-DAY-INCIDENT-WORKFLOW.md)  
**Index:** [00-EXECUTIVE-SUMMARY.md](00-EXECUTIVE-SUMMARY.md)
