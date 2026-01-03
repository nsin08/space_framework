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

### Option 1: Using Copilot Space (Recommended)

If working within a Copilot Space (e.g., `space_test`), use this prompt:

```markdown
[Role: Tech Lead] [Space: space_test]

I'm starting a new project. Help me integrate the space_framework governance system:

**Context:** This project will use the space_framework for SDLC governance.
The framework is already available as a reference in this Copilot space.

**Tasks:**

1. Add space_framework as a submodule to .github/:
   git submodule add https://github.com/nsin08/space_framework.git .github/space_framework

2. Create .github/copilot-instructions.md for this project:
   - Base it on: .github/space_framework/.github/copilot-instructions.md
   - Customize project-specific sections (see Part 1 template)
   - Add reference to Rule 11 (file organization & context hygiene)

3. Enable GitHub Actions enforcement workflows:
   - Copy all workflows from .github/space_framework/70-enforcement/ to .github/workflows/
   - Customize paths and enforcement level for this project
   - Recommended: Start with warnings, not blocking

4. Create initial issues from templates:
   - Use templates in .github/space_framework/50-templates/
   - Create at least one Epic and one Story to establish workflow
   - Test state transitions per Rule 01

5. Set up project context structure:
   - Create .context/handoff.md (team onboarding)
   - Create .context/project.md (project reference)
   - Add .context/decisions/ folder (for ADRs)
   - Ensure .gitignore excludes .context/tasks-*/

**Output:** 
- Working branch with initialized governance structure
- PR ready for review with all setup artifacts
- Clear next steps for team onboarding

What's blocking or unclear?
```

### Option 2: Standalone Project Bootstrap

If not using a Copilot Space, use this prompt:

```markdown
[Role: Tech Lead]

I'm starting a new project. Help me integrate the space_framework governance system:

1. Add this repo as a submodule to .github/:
   git submodule add https://github.com/nsin08/space_framework.git .github/space_framework

2. Copy/customize the copilot-instructions.md to the project root (.copilot-instructions.md)
   Template: .github/space_framework/.github/copilot-instructions.md
   
3. Enable the GitHub Actions enforcement workflows from .github/space_framework/70-enforcement/:
   - Copy all workflows to .github/workflows/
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