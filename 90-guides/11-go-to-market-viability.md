# Go-To-Market + Market Viability (Decision-Grade)

**Purpose:** Present credible product potential and market viability without hype  
**Audience:** Product, sales, diligence, and decision makers  
**Sources:** `.context/archives/one_more_step/06-PHASED-DELIVERY-PLAN.md`, `.context/archives/one_more_step/10-MARKET-VIABILITY.md`, `README.md`  
**Last Updated:** 2026-01-05  

---

## 1) Thesis (1 paragraph)

AI-assisted development is increasing software change volume and speed, but governance and audit evidence inside the developer workflow has not kept up. This creates structural risk (uncontrolled change, unclear approvals, missing evidence) that worsens as organizations scale and as audits/regulators scrutinize change control. `space_framework` exists to make SDLC governance enforced and auditable inside GitHub-native workflows (issues, labels, PRs, actions) so teams can move fast with AI without losing traceability, change control, and evidence quality.

---

## 2) ICP (ideal customer profile)

**Primary user (daily operator)**
- Engineering lead / delivery lead running teams in GitHub who needs consistent workflow, traceability, and evidence hygiene.
- DevSecOps/AppSec practitioner who needs enforceable gates and repeatable evidence in the SDLC.

**Buyer (economic decision maker)**
- Security/Compliance leadership when audit pain dominates.
- Engineering leadership when delivery drift, rework, and change-control failures dominate.

**This is NOT for**
- Teams not using GitHub (or not willing to standardize governance in GitHub).
- Teams with low compliance exposure where lightweight process discipline is sufficient.
- Organizations seeking a full GRC suite replacement (this is a GitHub-native wedge, not an Archer replacement).

---

## 3) Problem and urgency

**Structural pain (does not go away by trying harder)**
- Evidence debt: audit readiness needs traceability from idea -> change -> approval -> release; manual evidence collection is slow and error-prone.
- Workflow drift: local states/labels diverge, reporting becomes unreliable, and governance becomes social rather than enforced.
- AI acceleration: higher change volume increases governance and operational risk.

**Buying triggers (why now)**
- Upcoming audit or regulatory event; prior audit findings around change control/evidence.
- Security incident or outage tied to uncontrolled changes.
- Leadership mandate: allow AI-assisted dev, but enforce governance.
- Scaling point: more repos/teams and rising delivery drift.

---

## 4) Solution positioning

**Category framing**
- We are a GitHub-native SDLC governance control plane for regulated teams adopting AI-assisted delivery.

**Differentiation (hard to copy if executed well)**
1. Enforcement-first: rules are enforced (not suggested) using GitHub workflows and guardrails.
2. Evidence-by-default: the workflow requires/produces evidence artifacts as part of normal delivery.
3. GitHub-native: governance lives where work happens (issues, labels, PRs), reducing adoption friction.

**Alternatives (what users do today) and why switching is worth it**
- Jira/Confluence docs + manual checklists + ad-hoc labels + spreadsheets before audits.
- DevSecOps tools that gate code/security but do not solve end-to-end governance and evidence workflow.
- GRC platforms that hold controls, but still depend on manual evidence extraction from dev workflows.
- Switching is worth it when it measurably reduces audit preparation time and decreases governance defects (missing links, missing approvals, inconsistent state).

---

## 5) Market viability

**Beachhead niche (first wedge)**
- Regulated software teams already standardized on GitHub (often GitHub Enterprise) with recurring audit obligations.
- Wedge: governed SDLC enforcement and audit-ready evidence generation inside GitHub workflows.

**Expand surface (what you unlock next)**
- Deeper automation and enforcement (Phase 2: Enforcement).
- Compliance-ready reporting and scaling (Phase 3: Production).
- Evidence exports and integrations into existing GRC suites (future).

**Distribution reality (first 10 customers)**
- 3-5 design partners via network (security leaders / engineering directors with audit pain).
- 2-3 via GitHub-focused consultancies / DevSecOps service partners.
- 2-3 via targeted outbound to regulated GitHub Enterprise orgs with known audit schedules.

**Market sizing (what is defensible today)**
- There is no standard analyst category for "SDLC governance control plane"; anchor on adjacent markets.
- Defensible 2024 anchors (definition-dependent):
  - GRC/eGRC: ~USD 49B to ~USD 63B (sources in the market viability doc).
  - DevSecOps: ~USD 8.8B (source in the market viability doc).
- Present these as TAM anchors only; SAM requires buyer/budget validation.

---

## 6) Business model

**Pricing model candidates (and what budget it competes with)**
1. Per team or per repo subscription (engineering productivity / DevSecOps budgets).
2. Per org platform license (DevSecOps/AppSec platform budgets; sometimes shared with compliance).
3. Assisted adoption package (services + subscription), competing with consulting/integration budgets.

**Expected sales motion**
- Early: assisted adoption (workflow change management + governance setup).
- Later: self-serve adoption when onboarding can deliver value in under 1 hour.

**Assumption (explicit)**
- To sell broadly, this must be packaged beyond a repo template into a repeatable product/service offering.

---

## 7) Competitive landscape (substitutes grouped)

**GRC platforms (system of record)**
- ServiceNow GRC, Archer, OneTrust, AuditBoard
- Why they win: standardization, reporting, enterprise adoption
- Vulnerability: weak GitHub-native enforcement; evidence extraction remains manual

**DevSecOps and pipeline controls**
- Snyk, Checkmarx, Veracode; DIY policy-as-code (OPA/Conftest)
- Why they win: security signal depth and mature adoption
- Vulnerability: do not solve governance state + traceability + audit evidence end-to-end

**Work management and process**
- Jira + Confluence, Azure DevOps Boards
- Why they win: entrenched planning/reporting workflows
- Vulnerability: enforcement is social; drift between systems is common

**Platform primitives (native ecosystem)**
- GitHub Projects and GitHub ecosystem features
- Why they win: distribution and native presence
- Vulnerability: generic primitives; do not provide an opinionated governance operating model

**Consulting and internal playbooks**
- Big consulting firms and internal governance playbooks
- Why they win: perceived credibility, tailored guidance
- Vulnerability: expensive, not enforceable-by-default, does not scale without tooling

---

## 8) SWOT (no fluff)

**Strengths**
- Clear wedge: GitHub-native enforcement + evidence generation.
- Delivery plan exists with phases, milestones, and roles (but depends on validation).
- Real artifact flow demonstrated in repo (idea -> epic -> story -> PR -> release).

**Weaknesses (with mitigation or must-validate test)**
- Productization gap (currently a framework): must validate time-to-value in a design partner.
  - Test: adoption in < 1 day with minimal hand-holding.
- Category ambiguity: must test messaging and category framing with buyers.
  - Test: 10-15 interviews; measure whether buyers repeat your framing.
- Dependence on GitHub capabilities/org policies: must validate across common enterprise configurations.
  - Test: run pilots across multiple org setups; document constraints and fallbacks.

**Opportunities**
- AI adoption forces governance modernization; audit and security pressures are increasing.
- GitHub-native governance can become a standard operational layer for regulated teams.

**Threats (with mitigation or must-validate test)**
- GitHub or incumbents can absorb features.
  - Mitigation: win on opinionated operating model + evidence workflow + adoption playbooks.
- Procurement friction in regulated orgs.
  - Mitigation: start assisted with design partners; prove ROI with before/after metrics.
- Incumbent GRC suites already contracted.
  - Mitigation: position as complementary "evidence automation inside GitHub", not a replacement.

---

## 9) Risks and kill criteria

**Top 5 reasons this fails**
1. Buyers do not feel enough pain to change workflow.
2. ROI cannot be quantified (audit prep time, evidence defects, cycle time).
3. GitHub-native enforcement is not robust across enterprise constraints.
4. Messaging/category confusion slows deals.
5. Adoption requires too much consulting and becomes unscalable.

**Evidence that should force pivot/kill**
- After 15 buyer interviews, no clear buyer/budget owner emerges.
- Design partners require heavy customization that breaks standardization.
- Enforcement creates too many false positives, causing teams to disable guardrails.
- No measurable reduction in audit prep time or evidence defects after a pilot.

---

## 10) Talk track

**60-second pitch**
- AI accelerates change volume, but governance and audit evidence inside dev workflows is still manual. `space_framework` is a GitHub-native SDLC governance control plane that enforces workflow state, traceability, and evidence mapping through issues, labels, PR templates, and actions. The result is predictable delivery and audit-ready evidence without moving teams to a new tool. We start with regulated GitHub teams and prove ROI by reducing audit prep time and workflow drift.

**3-minute pitch**
- Regulated teams face the same audit problem repeatedly: proving that changes were requested, reviewed, approved, tested, and released, with traceability. Today that evidence is assembled manually across Jira/Confluence, ad-hoc labels, and spreadsheets. AI increases change volume and raises the cost of governance failure.  
- `space_framework` turns GitHub into an enforcement-first governance control plane. It standardizes artifacts (Idea/Epic/Story), enforces a state machine, and requires evidence mapping in PRs. Humans and AI agents follow the same rules so the audit trail is produced by default.  
- We are not replacing GRC suites; we are solving the SDLC evidence gap inside GitHub and making governance operational. Phase A is documentation plus light automation; later phases add deeper enforcement and reporting. We will validate with design partners using measurable outcomes: audit prep time reduction and fewer missing-evidence defects.

**1-slide summary**
- Problem: audit-ready SDLC evidence is manual and breaks under AI-accelerated change volume.
- Product: GitHub-native SDLC governance control plane (enforcement + evidence-by-default).
- Wedge: regulated GitHub teams; prove ROI via reduced audit prep time + reduced workflow drift.
- Why now: AI increases change volume; audits and security demand stronger change control.
- Next proof: 3 design partners, quantified before/after metrics, repeatable adoption in < 1 day.

