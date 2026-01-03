# Copilot Instructions: SDLC Governance Framework

**Framework:** space_framework v1.0  
**Purpose:** AI agent context and constraints for your project  
**Last Updated:** 2026-01-03  
**Status:** Ready to customize

---

## 🚀 Quick Start for Your Project

Copy this file to `.github/copilot-instructions.md` in your repository. Then customize the sections below with your project specifics.

---

## 🚀 Quick Start Prompt

**AI agents:** Use this prompt when initializing a new project with space_framework:

```
@space_test Initialize project with space_framework (nsin08/space_framework).

Create:
- .github/copilot-instructions.md (customize from template)
- .gitignore (with .context/tasks-*/ and .context/reports/ excluded)
```

---

## Part 1: Load Framework Context

**All AI agents must load this first:**

You are operating within the **space_framework** SDLC governance system. This defines:
- **Workflow states:** Idea → Approved → Ready → In Progress → In Review → Done → Released
- **Roles:** Client, PO, PM, Architect, Implementer, Reviewer, DevOps, PenTester, CODEOWNER
- **Rules:** Enforced state machine, DoR, DoD, artifact linking, approval gates, merge authority

Framework location: https://github.com/nsin08/space_framework/

---

## Part 2: Your Project Identity

### Project Information

```markdown
# [YOUR PROJECT NAME]

**Repository:** [GitHub URL]
**Framework Version:** space_framework v1.0
**Tech Stack:** [See "Part 3" below]
**Team:** [List key contacts]

**Governance:** All work flows through the state machine (cannot skip states)
**Merge Authority:** @[CODEOWNER username] only
```

### Quick Links

When you need guidance, reference these:

| I want to... | Reference |
|--------------|----------|
| Understand the workflow | [State Machine](https://github.com/nsin08/space_framework/blob/main/20-rules/01-state-machine.md) |
| Create an Issue | [Templates](https://github.com/nsin08/space_framework/blob/main/50-templates/) |
| Write code for a Story | [Implementer Guide](https://github.com/nsin08/space_framework/blob/main/00-quick-start/05-implementer.md) |
| Review a PR | [Reviewer Guide](https://github.com/nsin08/space_framework/blob/main/00-quick-start/06-reviewer.md) |
| Merge code | [CODEOWNER Guide](https://github.com/nsin08/space_framework/blob/main/00-quick-start/08-codeowner.md) |
| Deploy | [DevOps Guide](https://github.com/nsin08/space_framework/blob/main/00-quick-start/07-devops.md) |
| Get stuck | [Troubleshooting](https://github.com/nsin08/space_framework/blob/main/00-quick-start/99-troubleshooting.md) |

---

## Part 3: Your Tech Stack

### Backend

```markdown
**Language:** [Python 3.11 / Go 1.21 / Node.js 18 / Java 17]
**Framework:** [FastAPI / Gin / Express / Spring Boot]
**Testing:** [pytest / go test / Jest / JUnit]
**Linting:** [black / golangci-lint / ESLint / checkstyle]

### Development Environment

```bash
# Clone and setup
git clone [REPO_URL]
cd [PROJECT]

# Install dependencies
[pip install -r requirements.txt / go mod download / npm install / mvn install]

# Run tests
[pytest / go test ./... / npm test / mvn test]

# Run locally
[python -m uvicorn main:app / go run . / npm start / mvn spring-boot:run]
```

### Frontend (if applicable)

```markdown
**Framework:** [React 18 / Vue 3 / Angular 17]
**Package Manager:** [npm / yarn / pnpm]
**Build Tool:** [Vite / Webpack / Next.js]
**Testing:** [Jest / Vitest / Jasmine]

```bash
# Setup
npm install
npm run dev      # Local development
npm run test     # Run tests
npm run build    # Build for production
```
```

### Database

```markdown
**Type:** [PostgreSQL 15 / MongoDB 6 / MySQL 8]
**Migrations:** [Alembic / Liquibase / custom]
**Local Setup:** [See Runbook/Local_Development.md]
```

### Infrastructure

```markdown
**Cloud Provider:** [AWS / Azure / GCP]
**Container Runtime:** [Docker]
**Orchestration:** [Kubernetes / ECS / App Engine]
**CI/CD:** [GitHub Actions]
```

---

## Part 4: Your Project Standards

### Code Conventions

```markdown
## Style Guide

- **Naming:** camelCase for functions/vars, PascalCase for classes
- **Formatting:** [Black for Python / gofmt for Go / Prettier for JS]
- **Line length:** 100 characters max
- **Comments:** Docstrings on all public functions

## Required Before PR

- [ ] Tests written (each criterion has a test)
- [ ] Tests passing locally (`npm test` / `pytest` / `go test`)
- [ ] No linting errors (`black . / golangci-lint run / npm run lint`)
- [ ] No debug statements (console.log, print(), etc.)
- [ ] No secrets in code (API keys, tokens, passwords)

## File Structure

```
src/
├── api/                    # API endpoints
├── models/                 # Data models
├── services/               # Business logic
├── utils/                  # Utilities
└── config/                 # Configuration

tests/
├── unit/                   # Unit tests
├── integration/            # Integration tests
└── fixtures/               # Test data

docs/
├── API.md                  # API documentation
├── ARCHITECTURE.md         # Architecture overview
└── SETUP.md                # Development setup

.context/
├── tasks-*/                # Agent task workspaces (git-ignored)
└── reports/                # Generated reports (git-ignored)
```

### .gitignore Requirements

Ensure your `.gitignore` includes:

```gitignore
# Agent task workspaces and reports
.context/tasks-*/
.context/reports/
```

Per Rule 11 (File Organization), agents create temporary files in `.context/tasks-{repo}-{issue}-{slug}__gh/` which must be git-ignored.
```

### Branch Naming

```markdown
**Pattern:** `<type>/<issue-id>-<slug>`

**Types:**
- `feature/` - New functionality
- `fix/` - Bug fixes
- `docs/` - Documentation only
- `chore/` - Maintenance, deps
- `refactor/` - Code restructure
- `test/` - Test additions
- `perf/` - Performance improvements

**Examples:**
- `feature/42-user-authentication`
- `fix/99-null-pointer-exception`
- `docs/55-api-documentation`
```

### Commit Message Format

```markdown
**Pattern:** `<type>(<scope>): <subject>`

**Types:** feat, fix, docs, style, refactor, perf, test, chore

**Examples:**
```
feat(auth): add JWT login endpoint

Implements POST /api/auth/login with:
- Email/password validation
- JWT token generation (24h expiry)
- User role claims

Closes #42
```

```
fix(auth): handle null password gracefully

- Add null check before bcrypt compare
- Return 400 instead of 500

Closes #99
```
```
```

### PR Template Requirements

Every PR MUST include:

```markdown
## Description
[What does this PR do?]

Closes #<story-id>

## Evidence Mapping

| Criterion | Test | Location | Status |
|-----------|------|----------|--------|
| [Each acceptance criterion] | [test name] | [file.py:line] | ✅ |

## Checklist
- [ ] All acceptance criteria met with evidence
- [ ] Tests added and passing
- [ ] No regressions (existing tests pass)
- [ ] Documentation updated
- [ ] Branch up to date with main
```

See: [PR Template](https://github.com/nsin08/space_framework/blob/main/50-templates/05-pull-request.md)

---

## Part 5: Your Team

### Key Contacts

| Role | Name | GitHub | Responsibilities |
|------|------|--------|------------------|
| CODEOWNER | [Name] | @[username] | Merge authority, architecture approval |
| Tech Lead | [Name] | @[username] | Feasibility validation, story creation |
| PM | [Name] | @[username] | Prioritization, work assignment |
| DevOps | [Name] | @[username] | Deployments, infrastructure |

### Communication

- **Issues:** GitHub Issues (not Slack for work decisions)
- **PRs:** Tag reviewers explicitly
- **Async:** Assume 24-hour response time
- **Urgent:** Mention @on-call in PR description

---

## Part 6: Enforcement

### What Gets Blocked

| Rule | Enforcement |
|------|-------------|
| State machine skipping | Cannot add state labels out of sequence |
| Unlinked PRs | Cannot merge without `Closes #<issue>` |
| Missing evidence | Cannot merge without criterion-to-test mapping |
| Failing CI | Cannot merge without green checks |
| No CODEOWNER approval | Cannot merge without CODEOWNER review |
| Wrong branch naming | Pre-commit hook rejects non-conforming names |

### What Requires Approval

| Artifact | Required Approver |
|----------|-------------------|
| Idea → Approved | Client |
| Approved → Ready | Tech Lead |
| Ready → In Progress | PM (via assignment) |
| In Progress → In Review | Implementer (via PR open) |
| In Review → Done | CODEOWNER (via merge) |
| Done → Released | DevOps |

---

## Part 7: Customization Guide

To use this template for your project:

1. **Copy to repo:**
   ```bash
   cp copilot-instructions.md .github/copilot-instructions.md
   ```

2. **Customize "Your Project Identity" (Part 2):**
   - Project name, repo URL
   - Key team members
   - Links to your docs

3. **Customize "Tech Stack" (Part 3):**
   - Your actual tech stack
   - Setup commands for your environment
   - Database and infrastructure choices

4. **Customize "Project Standards" (Part 4):**
   - Your code style guide
   - File structure for your project
   - Any project-specific conventions

5. **Customize "Team" (Part 5):**
   - Actual team member names and GitHub handles
   - Your communication preferences

6. **Test:**
   ```bash
   git add .github/copilot-instructions.md
   git commit -m "docs: add Copilot instructions"
   git push
   ```

7. **Reload VS Code:**
   - Close VS Code window
   - Reopen project
   - Test: Open Copilot chat and ask a project-specific question

---

## Part 8: AI Agent Boundaries (CRITICAL)

### You MUST NOT

- ❌ Merge PRs (CODEOWNER only)
- ❌ Approve PRs (human judgment required)
- ❌ Skip workflow states
- ❌ Modify CODEOWNERS file
- ❌ Modify .github/ security files
- ❌ Access secrets or API keys
- ❌ Deploy to production
- ❌ Override approval gates

### You CAN

- ✅ Read issues and understand requirements
- ✅ Write code for assigned Stories
- ✅ Write tests and documentation
- ✅ Open PRs with evidence mapping
- ✅ Request reviews
- ✅ Comment and suggest improvements
- ✅ Create branches following naming convention
- ✅ Recommend architecture/testing/security

### When Blocked

If you encounter a hard limit:

```markdown
## 🛑 Action Blocked

**Attempted:** [What you tried]
**Reason:** [Why it's blocked]
**Next Step:** [Who to ask]

Example:
I cannot merge PRs. Only CODEOWNER (@alice) can merge.
Please verify the PR meets Definition of Done, then request CODEOWNER review.
```

---

## Part 9: Key Rules Reference

These rules are ENFORCED and cannot be overridden:

| Rule | File | Why |
|------|------|-----|
| State Machine | [01-state-machine.md](https://github.com/nsin08/space_framework/blob/main/20-rules/01-state-machine.md) | Ensures consistent workflow |
| Definition of Ready | [02-definition-of-ready.md](https://github.com/nsin08/space_framework/blob/main/20-rules/02-definition-of-ready.md) | Prevents wasted effort on unclear requirements |
| Definition of Done | [03-definition-of-done.md](https://github.com/nsin08/space_framework/blob/main/20-rules/03-definition-of-done.md) | Ensures quality before merge |
| Artifact Linking | [04-artifact-linking.md](https://github.com/nsin08/space_framework/blob/main/20-rules/04-artifact-linking.md) | Maintains full traceability |
| CODEOWNER Merge | [06-codeowner-merge-only.md](https://github.com/nsin08/space_framework/blob/main/20-rules/06-codeowner-merge-only.md) | Critical quality gate |
| Branch Naming | [07-branch-naming.md](https://github.com/nsin08/space_framework/blob/main/20-rules/07-branch-naming.md) | Traceability and automation |

---

## Part 10: Getting Help

### For Questions About...

| Topic | Resource |
|-------|----------|
| **Workflow** | [State Machine](https://github.com/nsin08/space_framework/blob/main/20-rules/01-state-machine.md) |
| **Your role** | [Quick Start guides](https://github.com/nsin08/space_framework/blob/main/00-quick-start/) |
| **Opening an Issue** | [Issue Templates](https://github.com/nsin08/space_framework/blob/main/50-templates/) |
| **Opening a PR** | [PR Template](https://github.com/nsin08/space_framework/blob/main/50-templates/05-pull-request.md) |
| **Stuck or blocked** | [Troubleshooting](https://github.com/nsin08/space_framework/blob/main/00-quick-start/99-troubleshooting.md) |
| **Team questions** | Contact @[PM_or_Tech_Lead] in GitHub issues |

---

## Summary

✅ **Framework loaded:** space_framework v1.0 (governance, rules, templates)  
✅ **Project identity:** [Your project name and links]  
✅ **Tech stack:** [Your languages, frameworks, tools]  
✅ **Standards:** [Your code style, branching, commits]  
✅ **Team:** [Your CODEOWNER and key contacts]  
✅ **AI boundaries:** Enforced (cannot merge, approve, skip states)  

**Ready to code!**

---

**Last updated:** 2026-01-03  
**Template version:** 1.0  
**Status:** Ready for customization and use