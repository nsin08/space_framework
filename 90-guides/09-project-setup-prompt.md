# Universal Project Setup Prompt — space_framework Integration

**Purpose:** Self-contained prompt to integrate space_framework governance into any new project  
**Audience:** Any collaborator, regardless of local setup  
**Method:** GitHub Copilot Spaces + GitHub repo reference (no local paths)

---

## Copy-Paste Setup Prompt

**Use this exact prompt in GitHub Copilot to set up a new project with space_framework governance:**

```
I'm setting up a new project that will follow space_framework SDLC governance.

REQUIRED ACTIONS:

1. CREATE .github/copilot-instructions.md with the following structure:

---
# Copilot Instructions: [PROJECT_NAME]

**Framework:** space_framework (SDLC Governance Control Plane)  
**Framework Repository:** https://github.com/nsin08/space_framework  
**Purpose:** [ONE_LINE_PROJECT_DESCRIPTION]  
**Last Updated:** [TODAY_DATE]

---

## Framework Integration

This project follows the **space_framework** governance model for AI-native SDLC enforcement.

**Load Framework Context:**
All governance rules are loaded from the framework repository. When working on this project, reference:

@workspace https://github.com/nsin08/space_framework

Or if using Copilot Spaces:

@space_framework

**Core Framework Principles:**
- **Enforcement-first:** Automation enforces policy, not documentation
- **State machine:** All work flows through: Idea → Approved → Ready → In Progress → In Review → Done → Released
- **Artifact linking:** Every PR links to Story, every Story links to Epic
- **Approval gates:** Only CODEOWNER can merge PRs
- **Evidence-based:** PRs require evidence (tests, screenshots, metrics)

---

## Essential Framework Files

When you need governance context, load these from https://github.com/nsin08/space_framework:

**Roles (10-roles/):**
- `00-shared-context.md` — ALWAYS load first for base constraints
- `05-implementer.md` — AI agent implementing Stories
- `06-reviewer.md` — AI agent reviewing PRs
- `09-codeowner.md` — Human maintainer (merge authority)

**Rules (20-rules/):**
- `01-state-machine.md` — Mandatory workflow states and transitions
- `02-definition-of-ready.md` — Exit criteria for state:ready
- `03-definition-of-done.md` — Exit criteria for state:done
- `04-artifact-linking.md` — PR → Story → Epic traceability
- `10-ai-agent-boundaries.md` — What AI agents can/cannot do
- `11-file-organization.md` — Where to place files (tests, temp, context)
- `12-label-taxonomy.md` — Standard label set and meanings

**Templates (50-templates/):**
- `01-idea.md` — Initial business need
- `02-epic.md` — Large feature breakdown
- `03-story.md` — Implementable unit of work
- `05-pull-request.md` — PR structure with evidence
- `05-dor-checklist.md` — Definition of Ready checklist
- `06-dod-checklist.md` — Definition of Done checklist

**Enforcement (70-enforcement/):**
- GitHub Actions workflows validate state transitions, artifact linking, approval gates
- Copy workflows from framework to project `.github/workflows/` as needed

---

## Project-Specific Context

**Project Name:** [PROJECT_NAME]  
**Repository:** [GITHUB_ORG]/[REPO_NAME]  
**Tech Stack:** [LANGUAGES/FRAMEWORKS]

### Build/Test Commands
```bash
# Build
[BUILD_COMMAND]

# Test
[TEST_COMMAND]

# Lint
[LINT_COMMAND]

# Run
[RUN_COMMAND]
```

### Architecture Overview
[2-3 SENTENCE ARCHITECTURE SUMMARY]

Key components:
- [COMPONENT_1]: [PURPOSE]
- [COMPONENT_2]: [PURPOSE]
- [COMPONENT_3]: [PURPOSE]

### Key Files
- [FILE_PATH_1]: [PURPOSE]
- [FILE_PATH_2]: [PURPOSE]
- [FILE_PATH_3]: [PURPOSE]

### File Organization (per Rule 11)
- **Application code:** `src/`, `lib/`, `app/` (standard project structure)
- **Tests:** `tests/unit/`, `tests/integration/`, `tests/e2e/`
- **Context docs:** `.context/` (project-level documentation)
- **Task working files:** `.context/tasks-{id}-{slug}__gh/` (temp files, gitignored)
- **CI/CD:** `.github/workflows/`

### Dependencies
[LIST_KEY_DEPENDENCIES_WITH_VERSIONS]

### Environment Variables
[LIST_REQUIRED_ENV_VARS_AND_PURPOSE]

---

## AI Agent Responsibilities

When working as an AI agent on this project:

### ✅ What You CAN Do
- Read/create issues following framework templates
- Implement code within assigned Story scope
- Push to feature branches: `feature/{story-#}/*` or `fix/{issue-#}/*`
- Open PRs linking to Stories: "Resolves #{story-#}"
- Run tests and provide evidence in PRs
- Request reviews (never self-approve)
- Write files per Rule 11 (tests in `tests/`, context in `.context/`)

### ❌ What You CANNOT Do
- Merge PRs (CODEOWNER only)
- Approve PRs (human reviewers only)
- Skip workflow states (enforced by GitHub Actions)
- Change issue state without meeting exit criteria
- Access secrets/credentials
- Write temp files to project root (Rule 11 violation)

### 🎯 Critical Workflow
1. Load framework context: `@space_framework` or reference GitHub repo
2. Read Story in `state:ready`
3. Create branch: `feature/{story-#}/{descriptor}`
4. Implement within Story acceptance criteria
5. Push commits with "fixes #{story-#}" or "feat(story-#): description"
6. Open PR with evidence (tests pass, screenshots, metrics)
7. Request reviewers
8. Wait for approval + CI pass
9. CODEOWNER merges

**Never skip states. Never self-merge. Always provide evidence.**

---

## Response Format (REQUIRED)

Every AI agent response MUST follow this structure for clarity and auditability:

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

---

## When You're Stuck

**Missing information?** Explicitly list what's needed:
```markdown
## ⚠️ Cannot Proceed
- Missing: Assignment to Story (required to create branch)
- Missing: Acceptance criteria in Story (needed to scope work)

Please provide above, then re-run with [Role: Implementer].
```

**Invalid state transition?** Check framework `20-rules/01-state-machine.md`:
```markdown
## ⚠️ Transition Blocked
Story cannot move from `state:in-progress` → `state:done` directly.
Required path: In Progress → In Review (PR required) → Done

Next: Open PR linking to this Story.
```

---

## Framework Home

**Repository:** https://github.com/nsin08/space_framework  
**Issues/Support:** https://github.com/nsin08/space_framework/issues  
**Documentation:** See framework README and 90-guides/

---
---

2. CREATE standard GitHub labels (if not already present):

Run this in GitHub CLI or web UI:

```bash
# State labels (state machine enforcement)
gh label create "state:idea" --color "d4c5f9" --description "Initial concept, needs approval"
gh label create "state:approved" --color "bfd4f2" --description "Approved, needs breakdown"
gh label create "state:ready" --color "0e8a16" --description "Ready for implementation"
gh label create "state:in-progress" --color "fbca04" --description "Work in progress"
gh label create "state:in-review" --color "ff9800" --description "PR under review"
gh label create "state:done" --color "5319e7" --description "Complete, not released"
gh label create "state:released" --color "000000" --description "Released to production"

# Type labels (artifact categorization)
gh label create "type:idea" --color "d4c5f9" --description "Business need"
gh label create "type:epic" --color "3e4b9e" --description "Large feature"
gh label create "type:story" --color "0075ca" --description "Implementable unit"
gh label create "type:task" --color "d4edda" --description "Technical task"
gh label create "type:bug" --color "d73a4a" --description "Bug fix"

# Priority labels
gh label create "priority:critical" --color "b60205" --description "Blocking issue"
gh label create "priority:high" --color "d93f0b" --description "Important"
gh label create "priority:medium" --color "fbca04" --description "Normal priority"
gh label create "priority:low" --color "0e8a16" --description "Nice to have"

# Role labels (assignment)
gh label create "role:client" --color "e99695" --description "Client/stakeholder"
gh label create "role:po" --color "f9d0c4" --description "Product Owner"
gh label create "role:pm" --color "fef2c0" --description "Project Manager"
gh label create "role:architect" --color "c5def5" --description "Architect"
gh label create "role:implementer" --color "c2e0c6" --description "Developer/Implementer"
gh label create "role:reviewer" --color "d4c5f9" --description "Code Reviewer"
gh label create "role:devops" --color "bfdadc" --description "DevOps Engineer"
gh label create "role:codeowner" --color "0e8a16" --description "CODEOWNER (merge authority)"
```

3. CREATE CODEOWNERS file (.github/CODEOWNERS):

```
# Default owner for everything (adjust to your team)
* @[GITHUB_USERNAME]

# Critical paths (require CODEOWNER approval)
/.github/ @[GITHUB_USERNAME]
/src/core/ @[GITHUB_USERNAME]
```

4. CONFIGURE branch protection rules (in GitHub web UI):

Navigate to: Settings → Branches → Add rule

Branch name pattern: `main`

Enable:
- [x] Require a pull request before merging
  - [x] Require approvals: 1
  - [x] Dismiss stale reviews when new commits are pushed
  - [x] Require review from Code Owners
- [x] Require status checks to pass before merging
  - [x] Require branches to be up to date before merging
- [x] Do not allow bypassing the above settings

Repeat for `develop` branch if using GitFlow.

5. OPTIONAL: Copy enforcement workflows

If you want automated validation, copy workflows from:
https://github.com/nsin08/space_framework/tree/main/70-enforcement

Recommended workflows to copy:
- `01-enforce-state-machine.yml` — Validates state transitions
- `02-enforce-artifact-linking.yml` — Ensures PR → Story → Epic links
- `06-pr-validation.yml` — Validates PR structure and evidence
- `07-issue-validation.yml` — Validates issue templates

Place in: `.github/workflows/`

---

PLACEHOLDERS TO REPLACE:

- [PROJECT_NAME]: Your project name (e.g., "ai_radar")
- [ONE_LINE_PROJECT_DESCRIPTION]: Brief purpose (e.g., "YouTube transcript intelligence platform")
- [TODAY_DATE]: Current date (YYYY-MM-DD)
- [GITHUB_ORG]: Your GitHub organization or username
- [REPO_NAME]: Your repository name
- [LANGUAGES/FRAMEWORKS]: Tech stack (e.g., "Python, FastAPI, PostgreSQL, Redis")
- [BUILD_COMMAND]: How to build (e.g., "npm run build" or "python setup.py build")
- [TEST_COMMAND]: How to test (e.g., "pytest" or "npm test")
- [LINT_COMMAND]: How to lint (e.g., "flake8" or "eslint .")
- [RUN_COMMAND]: How to run (e.g., "python main.py" or "npm start")
- [COMPONENT_*]: Key architectural components
- [FILE_PATH_*]: Important files in your project
- [LIST_KEY_DEPENDENCIES_WITH_VERSIONS]: Main dependencies
- [LIST_REQUIRED_ENV_VARS_AND_PURPOSE]: Environment variables needed
- [GITHUB_USERNAME]: Your GitHub username (for CODEOWNERS)

---

EXPECTED OUTCOME:

After running this prompt, your project will have:
✅ .github/copilot-instructions.md (framework-aware)
✅ GitHub labels (state machine + types + priorities + roles)
✅ CODEOWNERS file (merge authority defined)
✅ Branch protection rules configured
✅ Optional: Enforcement workflows active

All collaborators can now use "@space_framework" or load framework context from GitHub without local checkout.

---

NEXT STEPS AFTER SETUP:

1. Create your first Idea issue using template: https://github.com/nsin08/space_framework/blob/main/50-templates/01-idea.md
2. Assign to Product Owner for Epic breakdown
3. Follow state machine: Idea → Approved → Epic → Stories → Ready → Implementation
4. Reference framework guides in 90-guides/ for detailed workflows

Framework repository: https://github.com/nsin08/space_framework
```

---

## Quick Start Examples

### Example 1: Setting up "ai_radar" project

```
I'm setting up a new project that will follow space_framework SDLC governance.

[Use the full prompt above, replacing:]

- [PROJECT_NAME]: ai_radar
- [ONE_LINE_PROJECT_DESCRIPTION]: YouTube transcript intelligence and competitive analysis platform
- [GITHUB_ORG]: nsin08
- [REPO_NAME]: ai_radar
- [LANGUAGES/FRAMEWORKS]: Python 3.11, FastAPI, PostgreSQL, Redis, Celery
- [BUILD_COMMAND]: pip install -e .
- [TEST_COMMAND]: pytest tests/
- [LINT_COMMAND]: ruff check . && mypy src/
- [RUN_COMMAND]: uvicorn app.main:app --reload
- [COMPONENT_1]: Ingestion Layer — RSS-based YouTube discovery
- [COMPONENT_2]: Warehouse — Object storage + metadata DB
- [COMPONENT_3]: Processing — Transcription, summarization, analytics
- [GITHUB_USERNAME]: sachshar (CODEOWNER)
```

### Example 2: Setting up "ecommerce_api" project

```
I'm setting up a new project that will follow space_framework SDLC governance.

[Use the full prompt above, replacing:]

- [PROJECT_NAME]: ecommerce_api
- [ONE_LINE_PROJECT_DESCRIPTION]: RESTful API for e-commerce platform with order management
- [GITHUB_ORG]: mycompany
- [REPO_NAME]: ecommerce_api
- [LANGUAGES/FRAMEWORKS]: Node.js 20, Express, MongoDB, Redis
- [BUILD_COMMAND]: npm run build
- [TEST_COMMAND]: npm test
- [LINT_COMMAND]: npm run lint
- [RUN_COMMAND]: npm start
- [COMPONENT_1]: API Gateway — Request routing and auth
- [COMPONENT_2]: Order Service — Order lifecycle management
- [COMPONENT_3]: Payment Service — Payment processing integration
- [GITHUB_USERNAME]: tech_lead (CODEOWNER)
```

---

## Verification Checklist

After setup, verify:

- [ ] `.github/copilot-instructions.md` exists and references framework GitHub repo
- [ ] No local path references (no `D:\...` or `/home/...`)
- [ ] Framework context loadable via `@space_framework` or GitHub URL
- [ ] Standard labels created (state, type, priority, role)
- [ ] CODEOWNERS file exists with your username
- [ ] Branch protection enabled on `main` (and `develop` if applicable)
- [ ] Project-specific build/test commands documented
- [ ] Architecture overview provided
- [ ] Collaborators can run setup without local framework checkout

---

## Troubleshooting

**Q: Copilot doesn't recognize @space_framework**  
A: Create a Copilot Space first:
1. In GitHub Copilot, create new Space
2. Name it "space_framework"
3. Include repository: nsin08/space_framework
4. Use @space_framework in prompts

**Q: How do collaborators access framework without local checkout?**  
A: Framework rules are loaded from GitHub:
- Via Copilot Spaces: `@space_framework`
- Via direct reference: Load files from `https://github.com/nsin08/space_framework/...`
- No local checkout needed

**Q: Where do enforcement workflows come from?**  
A: Copy from framework repository:
```bash
# Clone framework temporarily
git clone https://github.com/nsin08/space_framework /tmp/framework

# Copy workflows
cp /tmp/framework/70-enforcement/*.yml .github/workflows/

# Commit to your project
git add .github/workflows/
git commit -m "Add space_framework enforcement workflows"
```

**Q: Can I customize framework rules for my project?**  
A: Framework rules are immutable (ensures consistency). Project-specific context goes in `.github/copilot-instructions.md` under "Project-Specific Context" section.

**Q: What if my project doesn't use GitHub Actions?**  
A: Core framework principles (state machine, artifact linking, approval gates) can be enforced manually. GitHub Actions workflows are optional automation. Update `.github/copilot-instructions.md` to note "Manual enforcement" for your CI/CD platform.

---

## Framework Evolution

**Framework Version:** v1.0 (as of 2026-01-09)  
**Compatibility:** Projects using this setup prompt will automatically get framework updates when loading context via GitHub  
**Breaking Changes:** Will be documented in framework CHANGELOG.md

---

**Maintained by:** nsin08  
**Framework Repository:** https://github.com/nsin08/space_framework  
**License:** [Framework License]
