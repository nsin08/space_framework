# Examples Index

**Purpose:** Practical examples demonstrating space_framework workflow patterns

---

## Artifact Examples (01-04)

Examples showing how artifacts flow through the workflow:

| File | Example | Shows |
|------|---------|-------|
| [01-epic-breakdown.md](01-epic-breakdown.md) | Epic → Stories | How to decompose Epic into implementable Stories |
| [02-pr-with-evidence.md](02-pr-with-evidence.md) | PR with evidence mapping | How to map success criteria to test evidence |
| [03-qa-review.md](03-qa-review.md) | QA review process | How to validate PRs against Definition of Done |
| [04-release-notes.md](04-release-notes.md) | Release notes generation | How to generate release notes from closed Stories |

---

## Role Prompt Examples (05-13)

Concrete examples for each of the 10 roles showing:
- How to invoke the role
- CLI commands to use
- Expected inputs/outputs
- Common scenarios

| File | Role | Stage | Key Examples |
|------|------|-------|-------------|
| [05-role-prompt-client.md](05-role-prompt-client.md) | Client | Intake | Feature request, bug report, performance issue |
| [06-role-prompt-product-owner.md](06-role-prompt-product-owner.md) | Product Owner | Intake → Spec Ready | Convert Idea to Epic, prioritize, define non-goals |
| [07-role-prompt-project-manager.md](07-role-prompt-project-manager.md) | Project Manager | Spec Ready → In Progress | Decompose Epic, estimate, track progress |
| [08-role-prompt-architect.md](08-role-prompt-architect.md) | Architect | Spec Ready | Technical design, feasibility review, trade-off analysis |
| [09-role-prompt-implementer.md](09-role-prompt-implementer.md) | Implementer | In Progress | Implement Story with tests, evidence mapping in PR |
| [10-role-prompt-reviewer.md](10-role-prompt-reviewer.md) | Reviewer | In Review | Validate evidence, approve/reject PR, request changes |
| [11-role-prompt-devops.md](11-role-prompt-devops.md) | DevOps | Done → Released | Merge PR, deploy staging/production, rollback, hotfix |
| [12-role-prompt-pen-tester.md](12-role-prompt-pen-tester.md) | Pen Tester | In Review (Security) | Security review, penetration testing, OWASP compliance |
| [13-role-prompt-codeowner.md](13-role-prompt-codeowner.md) | CODEOWNER | All (Governance) | Architectural review, service boundaries, refactor guidance |

---

## Comprehensive Guide (14)

| File | Purpose | Content |
|------|---------|----------|
| [14-role-prompts-all-roles.md](14-role-prompts-all-roles.md) | **Complete workflow walkthrough** | End-to-end example showing all 10 roles collaborating on a feature |

---

## How to Use Role Prompts

### Step 1: Identify Your Role

Match your current task to a role:

| If you need to... | Use Role |
|-------------------|----------|
| Report a problem or request a feature | Client (05) |
| Define business value and priorities | Product Owner (06) |
| Break down work and track progress | Project Manager (07) |
| Design technical architecture | Architect (08) |
| Write code and tests | Implementer (09) |
| Review code quality | Reviewer (10) |
| Deploy and release | DevOps (11) |
| Validate security | Pen Tester (12) |
| Ensure architectural compliance | CODEOWNER (13) |

### Step 2: Use the Role Prompt Pattern

```
[Role: <Role Name>]

<Your request with context>
```

**Example:**
```
[Role: Implementer]

Implement Story #51 (email service integration).
Follow architecture notes: Use AWS SES, async queue pattern.
```

### Step 3: Execute CLI Commands

Each role example includes specific CLI commands:

```bash
# Client creates Idea
gh issue create --title "..." --label "intake,idea"

# Product Owner converts to Epic
gh issue create --title "Epic: ..." --label "epic,spec-ready"

# Implementer creates branch
git checkout -b feature/51-email-service

# Implementer opens PR
gh pr create --title "feat: ... (Closes #51)"

# Reviewer approves
gh pr review 75 --approve

# DevOps merges and deploys
gh pr merge 75 --squash
```

---

## Example Workflow: Health Endpoint Feature

See [14-role-prompts-all-roles.md](14-role-prompts-all-roles.md) for complete end-to-end walkthrough:

1. **Client** reports: "Need health check endpoint"
2. **Product Owner** creates Epic with business value
3. **Project Manager** breaks into Stories
4. **Architect** designs technical approach
5. **Implementer** writes code + tests
6. **Reviewer** validates against success criteria
7. **Pen Tester** performs security review
8. **CODEOWNER** approves architectural changes
9. **DevOps** deploys to production
10. **Product Owner** validates feature meets requirements

---

## CLI Cheat Sheet

### Issues
```bash
gh issue create --title "..." --label "..." --body "..."
gh issue view <number>
gh issue comment <number> --body "..."
gh issue close <number> --reason "completed"
```

### Pull Requests
```bash
gh pr create --title "..." --body-file pr-template.md
gh pr view <number>
gh pr checkout <number>
gh pr review <number> --approve
gh pr review <number> --request-changes --body "..."
gh pr merge <number> --squash
```

### Deployments
```bash
gh workflow run deploy-staging.yml
gh workflow run deploy-production.yml
gh run watch
```

### Releases
```bash
gh release create v<version> --title "..." --notes "..."
```

---

## Pattern Reference

### Role Invocation Pattern
```
[Role: <Role>]
<Action> <Artifact> #<number>.
<Context or constraints>
```

### Evidence Mapping Pattern
```markdown
| Criterion | Status | Evidence |
|-----------|--------|----------|
| <Success criterion> | ✅ | <Test name> (file:line) PASSING |
```

### Issue Linking Pattern
```
Closes #<issue-number>
Parent: #<epic-number>
```

---

**Examples Version:** 1.0  
**Last Updated:** January 2026  
**Framework:** space_framework

**Next:** Review [14-role-prompts-all-roles.md](14-role-prompts-all-roles.md) for complete workflow example.
