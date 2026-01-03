# Copilot Instructions: [PROJECT_NAME]

**Project:** [Short description]  
**Repository:** [GitHub URL]  
**Framework:** space_framework (enforced governance)  
**Status:** Initialize with agent, then customize

---

## 1. Load Framework Context (REQUIRED)

All agents must load framework rules first:

```
@space_framework Load: 10-roles/00-shared-context.md
```

This provides:
- Mandatory state machine (Idea → Approved → Ready → In Progress → In Review → Done → Released)
- AI agent boundaries (cannot merge, approve, or skip states)
- Response format requirements
- All enforced rules

---

## 2. Your Project Identity

| Item | Value |
|------|-------|
| **Language** | [Python 3.11 / Go 1.21 / TypeScript / Java 17] |
| **Repository** | [URL] |
| **CODEOWNER** | @[username] |
| **Tech Lead** | @[username] |
| **PM** | @[username] |

---

## 3. Quick Start: Setup & Development

### Clone and Install

```bash
[REPLACE WITH YOUR ACTUAL COMMANDS]
git clone [REPO_URL]
cd [PROJECT]
# Example for Python:
# python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
```

### Run Tests

```bash
[REPLACE WITH YOUR ACTUAL COMMANDS]
# Example for Python:
# pytest tests/
# Example for Go:
# go test ./...
# Example for TypeScript:
# npm test
```

### Run Locally

```bash
[REPLACE WITH YOUR ACTUAL COMMANDS]
# Example for Python:
# python -m uvicorn main:app --reload
# Example for Node.js:
# npm run dev
```

### Linting & Formatting

```bash
[REPLACE WITH YOUR ACTUAL COMMANDS]
# Example for Python:
# black . && flake8 .
# Example for Go:
# golangci-lint run
# Example for TypeScript:
# npm run lint
```

---

## 4. Project Structure

```
[REPLACE WITH YOUR ACTUAL STRUCTURE]
src/
├── api/              # API endpoints
├── models/           # Data structures
├── services/         # Business logic
└── utils/            # Utilities

tests/
├── unit/             # Unit tests
└── integration/      # Integration tests

docs/
├── API.md            # API documentation
└── ARCHITECTURE.md   # Architecture overview
```

---

## 5. Code Standards

### Style & Formatting

- **Formatter:** [black / golangci-lint / prettier / etc.]
- **Linter:** [flake8 / eslint / etc.]
- **Line length:** 100 characters
- **Docstrings:** Required on all public functions

### Before Opening a PR

- [ ] Tests written for each acceptance criterion
- [ ] All tests passing locally
- [ ] No linting errors
- [ ] No debug statements (print, console.log, etc.)
- [ ] No secrets committed

### Naming Conventions

**Branches:**
```
feature/{story-#}-{slug}      # New feature (links to Story)
fix/{issue-#}-{slug}          # Bug fix (links to Issue)
docs/{issue-#}-{slug}         # Docs only
```

**Commits:**
```
feat(scope): description
fix(scope): description
docs(scope): description

Example:
feat(auth): add JWT token refresh

Implement POST /api/auth/refresh with:
- Validate refresh token
- Issue new access token (24h expiry)

Closes #42
```

---

## 6. Role-Based Entry Points

**When assigned a Story, load your role context:**

| I am a... | Load | Then |
|-----------|------|------|
| **Implementer** | `@space_framework 10-roles/05-implementer.md` | Write code for Story in `state:ready` |
| **Reviewer** | `@space_framework 10-roles/06-reviewer.md` | Review PRs against Definition of Done |
| **DevOps** | `@space_framework 10-roles/07-devops.md` | Manage deployments & infrastructure |
| **Architect** | `@space_framework 10-roles/04-architect.md` | Validate feasibility of Stories |

---

## 7. Hard Boundaries (Cannot Override)

❌ **You CANNOT:**
- Merge PRs (CODEOWNER only: @[username])
- Approve PRs (human reviewers only)
- Skip workflow states
- Change issue state without meeting exit criteria
- Access secrets or credentials

✅ **You CAN:**
- Read issues and understand requirements
- Write code for assigned Stories
- Open PRs with evidence mapping
- Request reviews
- Create branches with proper naming
- Comment and suggest improvements

See: `@space_framework 20-rules/10-ai-agent-boundaries.md`

---

## 8. Essential Workflows

### When Starting Work on a Story

1. Story must be labeled `state:ready`
2. Create branch: `feature/{story-#}-{slug}`
3. Implement within acceptance criteria
4. Commit with reference: `feat: description. Closes #{story-#}`

### When Opening a PR

1. Link to Story: `Resolves #{story-#}` in PR body
2. Map evidence: For each criterion, show test + location
3. Request reviews: @[CODEOWNER] + @[Tech Lead]
4. Example:

```markdown
## Closes
Resolves #42

## Evidence Mapping

| Criterion | Test | Location | Status |
|-----------|------|----------|--------|
| User can login with email | test_login_email | tests/unit/test_auth.py:L42 | ✅ |
| JWT token expires in 24h | test_token_expiry | tests/unit/test_auth.py:L67 | ✅ |

All acceptance criteria met with test evidence.
```

### When PR is In Review

- Address reviewer comments
- Do NOT self-approve
- When all reviews approved + CI green → ready for CODEOWNER to merge

---

## 9. Key Files in This Repo

| Need | File | Notes |
|------|------|-------|
| Create an issue | `@space_framework 50-templates/` | Use Idea, Epic, Story, or Task |
| Open a PR | `@space_framework 50-templates/05-pull-request.md` | Template example |
| Understand workflow | `@space_framework 20-rules/01-state-machine.md` | Core state machine |
| Definition of Done | `@space_framework 20-rules/03-definition-of-done.md` | What "done" means |
| Stuck or blocked | `@space_framework 00-quick-start/99-troubleshooting.md` | Common issues |

---

## 10. Team & Communication

### Key Contacts

| Role | Name | GitHub | Availability |
|------|------|--------|--------------|
| CODEOWNER | [Name] | @[username] | Merges & final approval |
| Tech Lead | [Name] | @[username] | Architecture & feasibility |
| PM | [Name] | @[username] | Prioritization & assignment |
| DevOps | [Name] | @[username] | Deployments |

### Communication Rules

- **Decisions:** GitHub Issues (not Slack)
- **Reviews:** Tag people explicitly in PRs
- **Async:** Assume 24-hour response time
- **Urgent:** Mention @[on-call] in PR description

---

## 11. Discovery: Fill In As You Learn

This template starts minimal. **Agents should populate as project evolves:**

- [ ] Run `git clone` locally and document exact steps
- [ ] Run tests locally and note any setup needed
- [ ] Identify actual file structure and update Section 4
- [ ] Identify actual code style in use and update Section 5
- [ ] Identify actual git flow (branch strategy) and update naming conventions
- [ ] Document any project-specific patterns (logging, error handling, etc.)

Store discoveries in `.context/project.md` (git-ignored) for future agents to reference.

---

## 12. GitHub Actions & Automation

The following workflows are ENFORCED (cannot override):

| Workflow | What It Checks | When |
|----------|----------------|------|
| State machine | Only valid state transitions | On issue label change |
| Artifact linking | PR links to Story | On PR open |
| Approval gates | Required reviews before merge | On PR approval |
| CI/CD | Tests pass, linting clean | On push |
| Code quality | Coverage, complexity thresholds | On PR |

All are defined in `@space_framework 70-enforcement/`

---

## Initialization Checklist

**Human does once, at project start:**

- [ ] Copy this file to `.github/copilot-instructions.md`
- [ ] Update Section 2: Team contacts and GitHub URLs
- [ ] Update Section 3: Actual setup commands for your project
- [ ] Update Section 4: Your project's actual file structure
- [ ] Update Section 5: Your code style and standards
- [ ] Update Section 10: Team member names and availability
- [ ] Commit and push: `git add .github/copilot-instructions.md && git commit -m "docs: Add copilot instructions for [PROJECT_NAME]"`
- [ ] Create `.context/project.md` for agent discoveries (git-ignored)

**Agents do on every task:**

1. Load framework: `@space_framework 10-roles/00-shared-context.md`
2. Load your role: `@space_framework 10-roles/{05-implementer,06-reviewer,07-devops,04-architect}.md`
3. Work within boundaries defined in Section 7
4. Document discoveries in `.context/project.md` for future agents

---

## Summary

✅ Framework rules loaded (state machine, DoR, DoD, boundaries)  
✅ Project identity established (team, repo, language)  
✅ Setup documented (clone, test, lint, run)  
✅ Code standards defined (style, naming, testing)  
✅ Roles & boundaries clear (implementer ≠ reviewer ≠ codeowner)  
✅ Communication patterns established (GitHub Issues, PR etiquette)  

**Ready to start work!**

---

**Template Version:** 2.0 (Lean, discovery-driven)  
**Framework:** space_framework (https://github.com/nsin08/space_framework)  
**Last Updated:** 2026-01-03  
**Next Step:** Replace all `[PLACEHOLDERS]` and commit to `.github/copilot-instructions.md`
