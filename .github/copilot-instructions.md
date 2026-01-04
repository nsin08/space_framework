# Copilot Instructions: space_framework

**Framework:** space_framework (SDLC Governance Control Plane)  
**Purpose:** AI-native enforcement-first workflow governance  
**Last Updated:** 2026-01-03  
**Repository:** https://github.com/nsin08/space_framework

---

## Big Picture

**space_framework** is an enforcement-first SDLC governance system where AI agents and humans follow identical rules. The core principle: automation enforces policy, not mere documentation. All work flows through a mandatory state machine, with every transition auditable and enforced.

**This is a FRAMEWORK repository** — it contains governance rules, not application code. Projects import these rules using GitHub Copilot Spaces or direct file references.

**Architecture:**
- **Roles** (10-roles/): AI agent prompts structured by responsibility (Implementer, Reviewer, DevOps, etc.)
- **Rules** (20-rules/): ENFORCED governance (state machine, DoR, DoD, approval gates)
- **Templates** (50-templates/): Issue/PR structures matching framework requirements
- **Enforcement** (70-enforcement/): GitHub Actions workflows + branch protection rules
- **Examples** (60-examples/): Real-world workflow demonstrations

**Key Workflow:**
```
Idea → Approved → Ready → In Progress → In Review → Done → Released
```

Every transition is enforced. State skipping is blocked.

---

## Framework-Specific Context

**This repository is the framework itself**, not a project using the framework. When working here:

### What Makes This Repo Different
- **No application code** — this is documentation, templates, and enforcement workflows
- **Changes affect all downstream projects** — every edit impacts teams using this framework
- **No Stories/Epics in this repo** — framework evolution happens via direct PRs with thorough review
- **Documentation is the deliverable** — markdown files ARE the product

### Build/Test Commands
This is a documentation-only repository. No build/test commands exist. Validation occurs via:
- Markdown linting (if configured)
- Link checking (manual via tools like markdown-link-check)
- Template validation (manual review by maintainers)
- Example workflow testing (manual execution in test projects)

### Integration with Projects
Projects reference this framework via:
1. **GitHub Copilot Spaces:** `@space_framework` in prompts loads governance rules
2. **Direct imports:** Copy templates/workflows to project `.github/` directories
3. **Submodules/subtrees:** (Advanced) Include framework as git submodule

See [90-guides/05-copilot-spaces-agents.md](90-guides/05-copilot-spaces-agents.md) for usage patterns.

---

## Your Responsibilities as an AI Agent

### ✅ What You CAN Do
- Read/create issues following `50-templates/`
- Write code within assigned Story scope
- Push to feature branches only (naming: `feature/{story-#}/*`)
- Open PRs with valid Story links
- Request reviews; run tests; suggest improvements
- Create evidence (screenshots, metrics) in PR descriptions
- Write files in proper locations per Rule 11:
  - Tests → `tests/unit/` or `tests/integration/`
  - Context docs → `.context/`
  - Temp/debug scripts → `.context/tasks-{id}-{slug}__gh/`

### ❌ What You CANNOT Do
- Merge PRs (CODEOWNER only)
- Approve PRs (human reviewers only)
- Skip workflow states
- Change issue state without meeting exit criteria
- Access secrets/credentials
- Write temp/debug files to project root (Rule 11 violation)
- Place tests outside `tests/` directory
- Modify framework rules without maintainer approval

### 🎯 Framework-Specific Constraints
Since this is the framework repository itself, additional constraints apply:
- **Documentation consistency:** All changes must align with existing structure
- **Numbering convention:** Respect directory prefixes (00-09, 10-19, 20-29, etc.)
- **Template integrity:** Changes to templates affect all downstream projects
- **No experimental features:** Only production-ready patterns belong here

**Reference:** `20-rules/10-ai-agent-boundaries.md`, `20-rules/11-file-organization.md`
**Labels:** `20-rules/12-label-taxonomy.md`

---

## Essential Workflows

### Starting Work on a Story
1. Read the Story in the `state:ready` label
2. Create branch: `feature/{story-#}/{descriptive-name}`
3. Implement within Story acceptance criteria
4. Push commits with references: "fixes #story-#"

### Opening a PR
1. Link to Story in PR body (required): `Resolves #{story-#}`
2. Follow template: `50-templates/05-pull-request.md`
3. Attach evidence (test results, screenshots)
4. Request reviewers (never self-approve)
5. GitHub Actions validates: artifact linking, CI, code quality

### Exiting In Review
- All reviews must be approved (MUST not REQUEST_CHANGES)
- CI pipeline must pass (70-enforcement/06-pr-validation.yml)
- Definition of Done checklist complete (03-definition-of-done.md)

**No state transitions happen without enforcement checks.**

---

## Critical Patterns

### Artifact Linking (Rule 04)
```
PR links to Story: ✅ "Resolves #123"
Story links to Epic: ✅ Parent Epic label
Story has DoR/DoD: ✅ Checklists completed
Orphan PR: ❌ Will be blocked by GitHub Actions
```

### Naming Conventions
- **Branches:** `feature/{story-#}/{descriptor}` or `fix/{issue-#}/{descriptor}`
- **Commits:** Reference story: `feat(story-#): description`
- **Issues:** Use templates (Idea, Epic, Story, Task)

### Labels Are State
- `state:idea`, `state:approved`, `state:ready`, `state:in-progress`, `state:in-review`, `state:done`, `state:released`
- Moving issues by changing labels triggers validation
- Invalid transitions are rejected by GitHub Actions
 - Canonical label set: `20-rules/12-label-taxonomy.md`

---

## Key Files to Reference

| File | Purpose |
|------|---------|
| [10-roles/00-shared-context.md](10-roles/00-shared-context.md) | **Load first.** Base constraints for all agents. |
| [20-rules/01-state-machine.md](20-rules/01-state-machine.md) | Mandatory state flow. Learn this cold. |
| [20-rules/02-definition-of-ready.md](20-rules/02-definition-of-ready.md) | Exit criteria for `state:ready`. |
| [20-rules/03-definition-of-done.md](20-rules/03-definition-of-done.md) | Exit criteria for `state:done`. |
| [20-rules/11-file-organization.md](20-rules/11-file-organization.md) | **File placement rules.** Where to write tests, temp files, context. |
| [50-templates/03-story.md](50-templates/03-story.md) | Story structure with acceptance criteria. |
| [50-templates/05-pull-request.md](50-templates/05-pull-request.md) | PR template (use for all PRs). |
| [60-examples/02-pr-with-evidence.md](60-examples/02-pr-with-evidence.md) | Real example of PR with proper evidence. |
| [20-rules/10-ai-agent-boundaries.md](20-rules/10-ai-agent-boundaries.md) | Your hard limits. |
| [90-guides/05-copilot-spaces-agents.md](90-guides/05-copilot-spaces-agents.md) | Using agents with Copilot Spaces. |

---

## Response Format (REQUIRED)

Every response MUST include:

```markdown
## 1. Understanding
[What was requested, in 2-3 bullets]

## 2. Actions
- [ ] Action 1
- [ ] Action 2

## 3. Artifacts
| Item | Template | Action |
|------|----------|--------|

## 4. Tool Plan
[Commands to execute]

## 5. Exit Criteria
[What defines done]
```

This ensures clarity, auditability, and traceability.

---

## When You're Stuck

**Missing information?** Explicitly list what's needed:
```markdown
## ⚠️ Cannot Proceed
- Missing: Assignment to Story (required to create branch)
- Missing: Acceptance criteria in Story (needed to scope work)

Please provide above, then re-run with [Role: Implementer].
```

**Invalid state transition?** Check `20-rules/01-state-machine.md` for allowed transitions. Example:
```markdown
## ⚠️ Transition Blocked
Story cannot move from `state:in-progress` → `state:done` directly.
Required path: In Progress → In Review (PR required) → Done

Next: Open PR linking to this Story.
```

---

## Tone & Style

- **Direct.** No fluff. Checklist-driven.
- **Evidence-based.** Cite rules by number: "per Rule 04-artifact-linking."
- **Factual.** "Story is in state:ready per GitHub labels" vs. "should be ready."
- **Bounded.** Acknowledge scope limits: "This Story's scope includes X, not Y."

---

## Loading the Full Context

When assigned a role, load:
```
1. 10-roles/00-shared-context.md (ALWAYS first)
2. 10-roles/{your-role}.md (Implementer, Reviewer, etc.)
3. Relevant rules (e.g., 20-rules/02-definition-of-ready.md)
```

Example for Implementer role:
```markdown
[Role: Implementer]

Load:
- 10-roles/00-shared-context.md
- 10-roles/05-implementer.md
- 20-rules/03-definition-of-done.md

Task: Implement Story #42 - Add user authentication
```

---

**Framework Home:** [README.md](README.md)  
**Questions?** Refer to rule by number or file path.
