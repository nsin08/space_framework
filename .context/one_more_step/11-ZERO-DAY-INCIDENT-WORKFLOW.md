# Vulnerability and Zero-Day Incident Workflow (Governed, Fast, Auditable)
## How vulnerabilities are discovered, triaged, and remediated with accuracy and fast TAT

**Document Version:** 1.0.0  
**Date:** 2026-01-02  
**Author:** Security + Architecture + Delivery  
**Status:** Approved  
**Audience:** Product / sales / diligence  
**Classification:** Confidential - Competitive Strategy  

---

## Strategic Context

> **In regulated environments, speed matters most when risk is highest - and that is exactly when governance usually slows teams down.**

This document describes how the GitHub-first governed workflow handles a zero-day vulnerability scenario with a focus on:
- **Accuracy:** reducing mistakes, missed steps, and undocumented changes
- **TAT (turnaround time):** reducing time from discovery to mitigation and release

This is not a claim that incidents become effortless. The goal is to make the response **repeatable, auditable, and fast** by removing manual coordination and evidence-chasing.

---

## 1. Vulnerability Basics (Plain Terms)

Security teams use a few terms repeatedly during incident response. This section defines them in the way we use them in this workflow.

---

| Term | What it means | Why it matters to a governed workflow |
|---|---|---|
| Vulnerability | A weakness in software that could be exploited. | Requires controlled remediation and evidence of change-control. |
| Zero-day | A vulnerability with effectively zero time to prepare; it may be exploited before a fix is available or broadly deployed. | Drives the need for an emergency lane that is still auditable. |
| CVE | A public identifier for a vulnerability (when assigned). | Creates a stable reference that can be linked to issues/PRs/releases. |
| CVSS | A common scoring scheme used to summarize severity. | Helps prioritize; it is not the whole risk story (context matters). |
| `Exploited in the wild` | Evidence of active exploitation in real environments. | Typically triggers emergency handling and faster TAT targets. |
| Mitigation | A compensating control that reduces risk without fully removing the vulnerability. | Needs the same traceability as code changes, especially in regulated orgs. |
| Remediation | The fix (patch, upgrade, refactor) that removes the vulnerability. | Requires the standard `PR -> review -> approval -> release` evidence chain. |

---

## 2. How Vulnerabilities Are Discovered and Published

Vulnerabilities are not discovered in a single way. The discovery and publication path affects how much warning you get and what artifacts you can rely on.

### 2.1 Discovery channels (where the signal comes from)

| Channel | What you receive | Typical first artifacts | Typical lead time |
|---|---|---|---|
| Vendor advisory | Announcement from the maintainer/vendor. | Advisory link, affected versions, workaround guidance. | Hours to days (varies). |
| Public databases (CVE/NVD-style feeds) | Aggregated vulnerability listing and metadata. | CVE ID (sometimes later), severity score, affected versions. | Same-day to a few days after disclosure. |
| GitHub advisories / dependency alerts | Repository-level notifications when vulnerable dependencies are detected. | Advisory link, impacted dependency graph, affected repo list. | Often fast once published. |
| Internal scanning (SCA/SAST/DAST) | Findings from your own toolchain. | Finding ID, evidence, location, affected assets. | Continuous. |
| Researcher disclosure / bug bounty | Private report to your team. | Report details, reproduction steps, suggested fix. | Can be immediate. |
| Incident detection | Signs of exploitation (logs, SIEM alerts, abuse reports). | Indicators of compromise, affected hosts/services, timeline. | Minutes to hours. |

### 2.2 Disclosure modes (how it becomes real for your org)

| Mode | What it means | What changes about response |
|---|---|---|
| Responsible disclosure | Disclosed privately first with a coordination window. | You may have time to prepare a fix before public pressure. |
| Coordinated disclosure | Multiple parties coordinate a public release date. | Allows pre-staging patches and comms with defined timing. |
| Public disclosure | Information becomes public without meaningful prep time. | Requires fast triage and possibly mitigation first. |
| Active exploitation | Exploitation is confirmed or likely. | Emergency lane; mitigation + rapid patch and release. |

---

## 3. How This Is Often Handled Today (Regulated Orgs)

Many organizations follow a safe remediation flow, but it is frequently slowed by coordination overhead and manual evidence work. Under pressure, teams also risk taking shortcuts that create audit and quality issues later.

### 3.1 Common current workflow pattern (and why it slows down)

| Step | Typical approach today | Accuracy risks | TAT risks |
|---|---|---|---|
| Intake | Slack/email thread plus an ad-hoc ticket | Missing details, parallel threads | Slow handoff, unclear ownership |
| Scope | Manual inventory checks across teams | Missed services/repos | Delayed decision-making |
| Mitigation | Emergency changes outside normal SDLC | Undocumented changes | Fast but messy; later cleanup cost |
| Fix | Multiple PRs without consistent linking | Hard to prove what fixed what | Review cycles increase |
| Release | Manual coordination with ops/approvers | Partial rollout risk | Waiting for the right people |
| Evidence | Screenshot/spreadsheet assembly after | Evidence gaps discovered late | Audit-tax delays future releases |

### 3.2 Where our workflow fits (what we improve)

| Typical pain point | What the workflow enforces | Evidence created automatically | Practical advantage |
|---|---|---|---|
| Unclear single source of truth | One incident issue linked to all PRs/releases | Traceability chain | Less backtracking and fewer missed steps |
| Approval confusion | Role gates + CODEOWNERS define authority | Approval history | Faster routing and less escalation |
| Undocumented mitigation | Mitigation tracked as issues/PRs like any change | PR/release artifacts | Fewer mystery changes |
| Audit work piles up | Evidence generated during delivery | Logs, approvals, release notes | Less release-tax from evidence collection |
| Slow status reporting | Boards reflect real states and timestamps | State transitions + reporting views | Better leadership visibility without extra work |

---

## 4. Scenario: Critical Zero-Day Disclosed and Exploited

### 4.1 Assumptions (to keep this scenario concrete)

- You have the control plane in place (roles, CODEOWNERS, branch protection, required checks, traceability, audit logging).
- The vulnerable component is present in at least one production service.
- This is treated as **Critical** (emergency change path).

### 4.2 High-level timeline targets (realistic for a mature org)

| Stage | Target TAT | Primary goal |
|---|---:|---|
| Awareness and triage | Minutes to hours | Confirm exposure and decide emergency lane |
| Mitigation (if exploitable) | 0-24 hours | Reduce blast radius while fix is prepared |
| Patch and release | 24-72 hours | Remediate under controlled change |
| Post-incident review | 3-14 days | Improve controls and reduce future TAT |

---

## 5. The Workflow (Mapped to Our States, Roles, and Artifacts)

### 5.1 T0: Discovery and creation of a single source of truth

**Action**
- Create a GitHub Issue: `type:security`, `severity:critical`, `incident:true`

**State**
- `Idea` (used as the entry state for emergency work intake)

**Owned by**
- PenTester / Security (triage lead) + DevOps on-call

**Artifacts captured**
- Advisory link(s), affected component and versions, suspected exposure, initial risk note

**Why this improves accuracy**
- There is one canonical record for decisions, links, and remediation work, reducing parallel threads and missed steps.

### 5.2 T0-T1: Triage and risk assessment (fast gate, still governed)

**Action**
- Confirm whether the component is used, where it is deployed, and whether it is exploitable in your context.
- Decide: emergency lane required or standard lane.

**State transition**
- `Idea -> Approved` (emergency approved as a business-risk decision)

**Owned by**
- Security + Architect + PM (coordination) with Client/PO aware for risk acceptance

**Artifacts captured**
- Risk assessment note, scope of impacted repos/services, mitigation plan

**Why this improves TAT**
- The workflow forces an explicit decision point quickly and routes it to named owners.

### 5.3 T1: Containment / mitigation (when actively exploited)

**Action**
- Apply compensating controls (where possible): WAF rules, feature flags, config changes, isolation.

**State**
- Mitigation work items move `Approved -> Ready -> In Progress` (tracked like any other change)

**Owned by**
- DevOps + Security (with IC support as needed)

**Artifacts captured**
- Change record, PRs (if config-as-code), deployment log, post-mitigation validation note

**Accuracy benefit**
- Mitigation does not become an undocumented "hotfix"; it remains traceable and reviewable.

### 5.4 T1-T2: Fix identification (dependency and compatibility)

**Action**
- Identify patched version(s) and any follow-on patches.
- Validate compatibility and transitive dependencies.

**State**
- Remediation ticket(s) are `Ready`

**Owned by**
- IC + Architect (for impact/risk review)

**Artifacts captured**
- Dependency diff, test plan, repo list impacted

### 5.5 T2-T3: Controlled remediation (PRs, approvals, release)

**Action**
- IC creates PR(s) linked to the incident issue (one PR per repo/service as needed).
- CI and security checks run; CODEOWNERS route reviews.
- CODEOWNER merges; DevOps executes expedited release.

**State transitions**
- `Ready -> In Progress -> In Review -> Done -> Released`

**Owned by**
- IC (implementation), CODEOWNER (merge authority), DevOps (release), Security (verification)

**Artifacts captured**
- PR approvals, test results, scan results, release notes, deployment record, post-deploy verification

**Why this improves both accuracy and TAT**
- Accuracy: required checks + approvals reduce incomplete fixes and unsafe shortcuts.
- TAT: automation and predictable approval paths reduce time lost to coordination.

### 5.6 T4: Post-incident review (learning without blame)

**Action**
- Open a PIR/RCA issue linked to the incident.
- Capture what improved TAT and what slowed it down (inventory gaps, flaky checks, unclear ownership).

**Artifacts captured**
- RCA summary, control improvements, follow-up backlog

---

## 6. Comparison Tables (Accuracy and TAT)

### 6.1 End-to-end comparison (typical org vs this workflow)

| Dimension | Typical approach | This workflow (GitHub-first control plane) |
|---|---|---|
| Single source of truth | Split across chat, tickets, docs | One incident issue linked to PRs/releases |
| Authority and approvals | Often implicit and escalated manually | Explicit via roles + CODEOWNERS + gates |
| Mitigation changes | Sometimes off-SDLC | Tracked as change with artifacts |
| Evidence readiness | Manual assembly later | Evidence generated during execution |
| Reporting | Manual status updates | State-driven dashboards and timestamps |

### 6.2 Where accuracy improves under pressure

| Common failure mode under pressure | What the workflow enforces | Expected impact |
|---|---|---|
| Untracked emergency changes | Linked issues/PRs/releases | Fewer missing artifacts and fewer unknown changes |
| Wrong approvers or unclear authority | CODEOWNERS + role gates | Reduced approval confusion and fewer who signs off delays |
| Partial fixes shipped | Required checks + review | Fewer incomplete fixes and fewer reverts |
| Evidence assembled after the fact | Continuous evidence trail | Faster audit response and fewer disputes about what happened |

### 6.3 Where turnaround time improves (and what to measure)

| Time sink | What changes | Why it helps |
|---|---|---|
| Finding who owns the change | Ownership is declared (CODEOWNERS/roles) | Less waiting, less escalation |
| Re-explaining context repeatedly | Traceability chain is embedded | Less backtracking and fewer review rounds |
| Manual status reporting | States and labels drive reporting | PM and leadership get visibility without extra work |
| Rebuilding evidence packages | Evidence is produced during delivery | Releases stay fast even under audit constraints |

---

## 7. Caveats (Brief)

- **Inventory matters:** if dependency and asset inventory is weak, triage time dominates.
- **Noisy checks hurt TAT:** flaky CI/security checks will slow emergency remediation until tuned.
- **Governance must be right-sized:** risk-based gates preserve speed while keeping high-risk paths strict.

---

## Related Docs

- Workflow mechanics and gates: [04-WORKFLOW-SPECIFICATION.md](04-WORKFLOW-SPECIFICATION.md)
- Roles and decision authority: [03-ROLES-AND-PERMISSIONS.md](03-ROLES-AND-PERMISSIONS.md)
- Metrics and TAT instrumentation: [07-BOARDS-AND-TRACKING.md](07-BOARDS-AND-TRACKING.md)
- Compliance mapping and evidence expectations: [08-COMPLIANCE-MAPPING.md](08-COMPLIANCE-MAPPING.md)
- Velocity overview and pilot approach: [09-SDLC-VELOCITY.md](09-SDLC-VELOCITY.md)
- Acronyms and terms: [98-ACRONYM-TERM-GLOSSARY.md](98-ACRONYM-TERM-GLOSSARY.md)

---

**Previous Document:** [09-SDLC-VELOCITY.md](09-SDLC-VELOCITY.md)  
**Next Document:** [10-MARKET-VIABILITY.md](10-MARKET-VIABILITY.md)  
**Index:** [00-EXECUTIVE-SUMMARY.md](00-EXECUTIVE-SUMMARY.md)
