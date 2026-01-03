# Copilot Instructions: SDLC Governance Framework

**Framework:** space_framework v1.0  
**Purpose:** AI agent context and constraints for your project  
**Last Updated:** 2026-01-03  
**Status:** Ready to customize

---

## 🚀 Quick Start for Your Project

Copy this file to `.github/copilot-instructions.md` in your repository. Then customize the sections below with your project specifics.

---

## 🚀 Prompt to Use at Project Start

**AI agents:** Use this prompt when initializing a new project with space_framework:

### Option 1: Using Copilot Space (Recommended - No Submodule)

If working within a Copilot Space (e.g., `space_test`), use this minimal prompt:

```markdown
@space_test Initialize new project with space_framework governance.

Reference: nsin08/space_framework

Setup:
1. .github/copilot-instructions.md (based on space_framework/.github/copilot-instructions.md)
2. .gitignore (with .context/tasks-*/ and .context/reports/)
3. .github/workflows/ (copy enforcement workflows from space_framework/70-enforcement/)
4. .context/ structure (handoff.md, project.md, decisions/)

Customize for this project and create setup PR.
```

**Why no submodule?** The Copilot space already has access to nsin08/space_framework - agents can reference it directly without adding as a submodule.

### Option 2: Standalone Project Bootstrap (With Submodule)

If NOT using a Copilot Space, use this prompt:

```markdown
[Role: Tech Lead]

I'm starting a new project. Help me integrate the space_framework governance system:

1. Add this repo as a submodule to .github/:
   git submodule add https://github.com/nsin08/space_framework.git .github/space_framework

2. Copy/customize the copilot-instructions.md to .github/:
   Template: .github/space_framework/.github/copilot-instructions.md
   
3. Enable the GitHub Actions enforcement workflows:
   - Copy all workflows from .github/space_framework/70-enforcement/ to .github/workflows/
   - Customize paths for this project
   
4. Create initial Epic and Story issues using templates from:
   - .github/space_framework/50-templates/

5. Set up .context/ folder structure:
   - Create .context/handoff.md, .context/project.md
   - Create .context/decisions/ for ADRs
   - Verify .gitignore has .context/tasks-*/

What's the next step to get started?
```

---

## Part 1: Load Framework Context