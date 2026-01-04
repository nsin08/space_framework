# Guide: Project Initialization with space_framework

**Purpose:** How to bootstrap a new project with space_framework governance  
**Audience:** DevOps, Tech Leads, Project Managers  
**Last Updated:** 2026-01-03

---

## Overview

When starting a new project with space_framework, you need:

1. **Framework rules** (enforced, shared across all projects) → via `@space_framework`
2. **Project context** (tech stack, team, setup) → in `.github/copilot-instructions.md`
3. **Agent discovery** (fill gaps as you learn) → in `.context/project.md` (git-ignored)

This guide explains how to set up these layers efficiently.

---

## When to Use This Guide

✅ **Use if:**
- Starting a brand new project
- Adding space_framework to an existing project
- Bringing a project from minimal governance to full framework adoption

❌ **Skip if:**
- Project already has `.github/copilot-instructions.md` in place
- You're just coding (framework is already initialized)

---

## Two Templates: V1 vs V2

### COPILOT-INSTRUCTIONS-TEMPLATE.md (V1)

**When to use:** Never. This is deprecated for new projects.

**Why:** 
- 400+ lines with redundancy
- Copies entire framework rules into each project
- Prescriptive (assumes all tech stacks upfront)
- Hard to maintain

---

### COPILOT-INSTRUCTIONS-TEMPLATE-V2.md (V2)

**When to use:** Always. This is the current best practice.

**Why:**
- ~325 lines, lean and discovery-driven
- Delegates framework rules to `@space_framework` (DRY)
- Single language per project (realistic)
- Designed for agent discovery

**Structure:**
- Section 1: Load framework (one-liner)
- Sections 2-5: Project identity, setup, structure, standards
- Sections 6-10: Roles, boundaries, workflows, contacts
- Section 11: Discovery checklist (fill as you learn)
- Sections 12-13: Automation and initialization checklist

---

## Step-by-Step Initialization

### Step 1: Copy V2 Template

```bash
curl -s https://raw.githubusercontent.com/nsin08/space_framework/main/COPILOT-INSTRUCTIONS-TEMPLATE-V2.md \
  > .github/copilot-instructions.md
```

Or manually copy from this repo: `COPILOT-INSTRUCTIONS-TEMPLATE-V2.md`

---

### Optional: Install templates + workflows via Python (recommended)

Use Python 3.11 in a virtual environment to install templates/workflows into a target repo:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python scripts/install_framework.py --source-root /path/to/space_framework --repo-root /path/to/your-repo
```

On Windows PowerShell:

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python scripts\install_framework.py --source-root C:\path\to\space_framework --repo-root C:\path\to\your-repo
```

### Step 2: Gather Minimal Information

**These are the ONLY things you need day-1:**

| Field | Example | Required? |
|-------|---------|-----------|
| Project name | "auth-service" | ✅ |
| Repository URL | `https://github.com/myorg/auth-service` | ✅ |
| Primary language | Python 3.11 | ✅ |
| CODEOWNER GitHub handle | @alice | ✅ |
| Tech Lead GitHub handle | @bob | ✅ |
| PM GitHub handle | @charlie | ✅ |

**Everything else** (file structure, exact setup commands, code style details) will be discovered as you build.

### Step 3: Edit Sections 1-5 & 10

Use the minimal info to populate:

1. **Section 1:** Already complete (framework loading)
2. **Section 2:** Project Identity (name, repo, language, contacts)
3. **Section 3:** Setup & Development (basic commands, examples only)
4. **Section 4:** Project Structure (placeholder, will refine later)
5. **Section 5:** Code Standards (basic guidance, will detail later)
6. **Section 10:** Team & Communication (actual contacts)

**Example after Step 3:**

```markdown
## 2. Your Project Identity

| Item | Value |
|------|-------|
| **Language** | Python 3.11 |
| **Repository** | `https://github.com/myorg/auth-service` |
| **CODEOWNER** | @alice |
| **Tech Lead** | @bob |
| **PM** | @charlie |

## 3. Quick Start: Setup & Development

### Clone and Install

```bash
git clone https://github.com/myorg/auth-service
cd auth-service
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

### Run Tests

```bash
pytest tests/
```

[... rest of template ...]
```

### Step 4: Create `.context/project.md`

Add to `.gitignore`:

```
# Agent workspace (temporary, not committed)
.context/tasks-*/
.context/reports/
```

Create `.context/project.md`:

```markdown
# auth-service Context

## Discovery Checklist

- [ ] Local setup steps verified
- [ ] Test framework identified (pytest)
- [ ] Linting tool identified (black/flake8)
- [ ] File structure documented
- [ ] Database/infrastructure choices noted
- [ ] Deployment process documented

## Architecture Notes

[To be filled as project evolves]

## Known Patterns

[To be filled as agents discover]

## Tech Decisions

[Log decisions made during development]
```

### Step 5: Commit & Test

```bash
git add .github/copilot-instructions.md .context/project.md .gitignore
git commit -m "docs: Initialize space_framework governance"
git push
```

### Step 6: Verify in VS Code

1. Close VS Code completely
2. Reopen the repository
3. Open Copilot Chat
4. Ask a project question: "What are the setup steps for this project?"
5. Copilot should reference `.github/copilot-instructions.md`

---

## Agent Discovery Workflow

Once initialized, agents populate the template as they work:

### Phase 1: Setup Discovery

**Agent task:** "Set up local development environment"

```markdown
@space_framework Load: 10-roles/07-devops.md

[Role: DevOps]
Task: Document actual setup steps for [PROJECT]

Steps:
1. Clone repository and run setup commands
2. Run tests locally
3. Identify any undocumented requirements
4. Update .context/project.md with exact setup

Output: Verified setup steps in .context/project.md
```

**Agent updates Section 3 (Setup & Development) with exact, tested commands.**

### Phase 2: Structure Discovery

**Agent task:** "Document the project structure"

```markdown
@space_framework Load: 10-roles/04-architect.md

[Role: Architect]
Task: Map project structure for [PROJECT]

Steps:
1. Explore actual file organization
2. Identify key directories (src/, tests/, docs/, etc.)
3. Document module organization
4. Update .context/project.md with structure diagram

Output: Verified structure in .context/project.md
```

**Agent refines Section 4 (Project Structure).**

### Phase 3: Standards Discovery

**Agent task:** "Document code standards in use"

```markdown
@space_framework Load: 10-roles/06-reviewer.md

[Role: Reviewer]
Task: Document code standards for [PROJECT]

Steps:
1. Review existing code
2. Identify style patterns (naming, formatting, docstrings)
3. Identify test coverage expectations
4. Identify error handling patterns
5. Update .context/project.md with observations

Output: Documented standards in .context/project.md
```

**Agent refines Section 5 (Code Standards).**

### Phase 4: Patterns Discovery

**Agent task:** "Document project-specific patterns"

```markdown
@space_framework Load: 10-roles/05-implementer.md

[Role: Implementer]
Task: Document recurring patterns in [PROJECT]

Examples to discover:
- How are API errors handled? (custom exception classes?)
- How is logging configured? (structured logging?)
- How is configuration managed? (environment variables? config files?)
- How are database migrations handled?
- How are dependencies injected?
- Any project-specific utilities or decorators?

Output: Pattern documentation in .context/project.md
```

**Agent identifies and documents patterns for future team members.**

---

## What NOT to Do

❌ **Don't:**
- Copy entire framework rules into project (defeats the purpose)
- List 10+ technology options (pick one)
- Require completion of all fields before first agent task
- Create a 50+ page procedures manual
- Copy V1 template (it's deprecated)

✅ **Do:**
- Use V2 template (lean and discovery-driven)
- Fill only critical fields day-1
- Let agents discover and document patterns
- Keep it under 350 lines
- Use `@space_framework` to reference governance rules

---

## Common Questions

### Q: Should humans or agents fill in the template?

**A: Both.**

- **Humans (day-1):** Project identity, team contacts, basic setup
- **Agents (ongoing):** Discover actual setup, structure, standards, patterns
- **Humans (review):** Verify agent discoveries make sense

### Q: What if we don't know the tech stack day-1?

**A: That's fine.**

Section 2 has examples: `[Python 3.11 / Go 1.21 / TypeScript / Java 17]`

Pick the one you're using. Everything else (exact versions, frameworks) can be refined later in `.context/project.md`.

### Q: Should we use V1 if we have a complex project?

**A: No.**

V2 scales to complex projects. Use the `.context/project.md` discovery process to document complexity as you learn it. This is actually better than trying to predict everything upfront.

### Q: How often should we update the file?

**A: As patterns stabilize.**

- Week 1-2: Agent discovery phase (frequent updates to `.context/project.md`)
- Week 3+: Patterns stable (update `.github/copilot-instructions.md` quarterly or when tech stack changes)

### Q: Can we use Copilot Spaces to avoid local customization?

**A: Eventually, yes.**

For now:
1. Initialize with local `.github/copilot-instructions.md` (V2)
2. Get project running
3. Once stable, you can optionally create a Copilot Space for your project

See: [90-guides/05-copilot-spaces-agents.md](05-copilot-spaces-agents.md)

---

## Summary Checklist

**One-time setup (human):**
- [ ] Copy COPILOT-INSTRUCTIONS-TEMPLATE-V2.md to `.github/copilot-instructions.md`
- [ ] Fill Sections 2, 3, 5, 10 with minimal project info
- [ ] Create `.context/project.md` for discoveries
- [ ] Update `.gitignore` with `.context/tasks-*/` and `.context/reports/`
- [ ] Commit and push
- [ ] Test in VS Code

**Ongoing (agents):**
- [ ] Run setup phase: discover and document exact setup steps
- [ ] Run structure phase: document actual file organization
- [ ] Run standards phase: document code style and testing approach
- [ ] Run patterns phase: document recurring patterns and conventions
- [ ] Log all discoveries in `.context/project.md`

**Maintenance (human, quarterly):**
- [ ] Review agent discoveries
- [ ] Update `.github/copilot-instructions.md` with stable patterns
- [ ] Clean up `.context/project.md` (keep only still-relevant notes)

---

## Template Versions

| Version | Location | Status | Use For |
|---------|----------|--------|---------|
| V1 | `COPILOT-INSTRUCTIONS-TEMPLATE.md` | Deprecated | ❌ Do not use |
| V2 | `COPILOT-INSTRUCTIONS-TEMPLATE-V2.md` | Current | ✅ All new projects |

---

## Integration with Copilot Spaces (Optional)

Once your project is established, you can optionally create a Copilot Space:

```markdown
Space Name: @[project-name]
Location: This repository

Indexed:
- .github/copilot-instructions.md (project context)
- docs/ (project documentation)
- ARCHITECTURE.md (system design)
```

Then agents load:
```
@space_framework Load governance rules
@[project-name] Load project context

[Role: Implementer]
Task: ...
```

See: [90-guides/05-copilot-spaces-agents.md](05-copilot-spaces-agents.md)

---

**Framework Home:** [README.md](../README.md)  
**Templates:** [COPILOT-INSTRUCTIONS-TEMPLATE-V2.md](../COPILOT-INSTRUCTIONS-TEMPLATE-V2.md)  
**Agent Roles:** [10-roles/](../10-roles/)
