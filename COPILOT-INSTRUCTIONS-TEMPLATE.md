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

```markdown
[Role: Tech Lead]

I'm starting a new project. Help me integrate the space_framework governance system:

1. Add this repo as a submodule to .github/:
   git submodule add https://github.com/nsin08/space_framework.git .github/space_framework

2. Copy/customize the copilot-instructions.md to the project root (.copilot-instructions.md)
   Template: .github/space_framework/COPILOT-INSTRUCTIONS-TEMPLATE.md
   
3. Enable the GitHub Actions enforcement workflows from .github/space_framework/70-enforcement/:
   - Copy all workflows to .github/workflows/
   - Customize paths for this project
   
4. Create initial Epic and Story issues using templates from:
   - .github/space_framework/50-templates/

What's the next step to get started?
```

---

## Part 1: Load Framework Context