# Guide: Using Agents with GitHub Copilot Spaces

**Purpose:** How to invoke and manage AI agents within the space_framework using Copilot Spaces  
**Audience:** Teams, Project Managers, AI Agent Operators  
**Last Updated:** 2026-01-03

---

## Quick Summary

**Copilot Spaces** provide isolated contexts where AI agents have access to:
- Framework rules and governance (space_framework)
- Project-specific documentation and patterns
- Issue templates and examples
- Context from the current repository

Instead of embedding framework knowledge in each prompt, agents load context from spaces: `@space_test` or `@space_project`.

---

## 1. Space Architecture

### 1.1 Two-Space Model

| Space | Purpose | Contents | Who Accesses |
|-------|---------|----------|--------------|
| **space_framework** (nsin08/space_framework) | Governance rules | Rules, roles, templates, enforcement patterns | All projects |
| **space_project** (project-specific) | Project context | Tech stack, patterns, runbooks, team info | Project team |

### 1.2 Loading Context in Prompts

Agents reference spaces using `@mention` syntax:

```markdown
@space_framework Load governance context
@space_project Load project context
```

This tells Copilot to pull framework knowledge into the conversation without embedding it in the prompt.

---

## 2. Agent Invocation Patterns

### 2.1 Basic Pattern: Load + Task

```markdown
@space_framework Load context.

[Role: Implementer]

Task: Implement Story #42 - Add user authentication

Constraints:
- Must complete acceptance criteria in issue
- Follow code style in project patterns
- Create PR with evidence mapping per Rule 04
```

### 2.2 Multi-Space Context

For projects using both framework and project spaces:

```markdown
@space_framework Load governance rules and state machine.
@space_project Load project patterns and tech stack.

[Role: Reviewer]

Review PR #75: User authentication feature

Validate:
- Acceptance criteria met per Definition of Done
- Evidence mapping complete per Rule 04
- Code follows project patterns
- All tests passing
```

### 2.3 Troubleshooting/Blocking Issues

```markdown
@space_framework Load state machine rules.

[Role: Implementer] [Issue: Stuck]

Cannot transition Story #42 from In Progress → In Review.

What's blocking?
- PR opened but CI failing
- Need to understand state machine transitions

Per Rule 01, what's the next step?
```

---

## 3. Using Agent Roles with Spaces

Each role has specific responsibilities. Reference the role from space_framework:

### 3.1 Implementer

```markdown
@space_framework Load Implementer role (10-roles/05-implementer.md)
@space_project Load project tech stack

[Role: Implementer]

Assigned to Story #42: Add user authentication

1. Read acceptance criteria
2. Create feature branch per Rule 07
3. Write tests per Definition of Done
4. Open PR with evidence mapping per Rule 04

What's the first step?
```

### 3.2 Reviewer

```markdown
@space_framework Load Reviewer role and Definition of Done (20-rules/03-definition-of-done.md)
@space_project Load code standards

[Role: Reviewer]

Review PR #75 for:
- ✅ Acceptance criteria met (evidence required)
- ✅ Tests added and passing
- ✅ Code follows project standards
- ✅ No security issues
- ✅ Branch up to date with main

Approve or request changes?
```

### 3.3 CODEOWNER

```markdown
@space_framework Load CODEOWNER role and merge requirements (20-rules/06-codeowner-merge-only.md)

[Role: CODEOWNER]

PR #75 is ready to merge:
- ✅ All reviews approved
- ✅ Definition of Done checklist complete
- ✅ CI pipeline passing
- ✅ No conflicts with main

Can I merge? (Only CODEOWNER can perform merge)
```

---

## 4. Initializing a New Project with Spaces

### 4.1 One-Time Setup

**Step 1: Use the template prompt**

```markdown
@space_framework Initialize project with space_framework (nsin08/space_framework).

Create:
- .github/copilot-instructions.md (customize from template)
- .gitignore (with .context/tasks-*/ and .context/reports/ excluded)
```

**Step 2: Customize .github/copilot-instructions.md**

Use [COPILOT-INSTRUCTIONS-TEMPLATE-V2.md](../COPILOT-INSTRUCTIONS-TEMPLATE-V2.md) from space_framework.

Customize:
- Part 2: Project Identity (name, repo, team)
- Part 3: Tech Stack (your languages/frameworks)
- Part 4: Project Standards (your code style, file structure)
- Part 5: Team (your CODEOWNER and contacts)

**Step 3: Create space_project (optional)**

For complex projects, create a Copilot Space with:
- Project README and architecture docs
- Runbooks and setup guides
- Code patterns and examples
- Team information

Then reference it as `@space_project` in prompts.

---

## 5. Context Loading Checklist

### 5.1 What Agents Load from Spaces

When you mention `@space_framework`, agents access:

- ✅ [10-roles/](../10-roles/) - Role definitions and responsibilities
- ✅ [20-rules/](../20-rules/) - Enforced governance rules
- ✅ [50-templates/](../50-templates/) - Issue/PR templates
- ✅ [70-enforcement/](../70-enforcement/) - GitHub Actions workflows
- ✅ [00-quick-start/](../00-quick-start/) - Role-specific quick guides
- ✅ [README.md](../README.md) - Framework overview

When you mention `@space_project`, agents access:

- ✅ `.github/copilot-instructions.md` - Project governance
- ✅ Architecture docs and design decisions
- ✅ Tech stack and setup guides
- ✅ Code patterns and examples
- ✅ Team contacts and communication preferences

---

## 6. Common Agent Workflows

### 6.1 Feature Implementation Workflow

```markdown
@space_framework Load Implementer role and state machine.
@space_project Load tech stack and code patterns.

[Role: Implementer]

Implement Story #42: Add user authentication

Requirements:
- Acceptance criteria in issue #42
- Must pass tests and linting
- PR must have evidence mapping per Rule 04
- Create branch: feature/42-user-auth per Rule 07

What's my first step?
```

**Agent will:**
1. Read Story #42
2. Check acceptance criteria
3. Create proper branch
4. Guide you through implementation
5. Remind you of PR requirements

### 6.2 Code Review Workflow

```markdown
@space_framework Load Reviewer role and Definition of Done.
@space_project Load code standards.

[Role: Reviewer]

Review PR #75 against Definition of Done:
- [ ] All acceptance criteria met with evidence
- [ ] Tests passing
- [ ] No regressions
- [ ] Documentation updated
- [ ] Code follows standards

Should I approve or request changes?
```

**Agent will:**
1. Check against DoD checklist
2. Validate evidence mapping
3. Review code quality
4. Approve or request changes with clear feedback

### 6.3 Release Workflow

```markdown
@space_framework Load DevOps role and release rules.
@space_project Load deployment procedures.

[Role: DevOps]

Release v1.2.0 to production:
- Feature branch: main
- Latest commit: abc1234
- All tests passing
- Release notes ready

Can I proceed with release?
```

**Agent will:**
1. Validate release readiness
2. Guide deployment steps
3. Confirm release notes format
4. Provide post-deployment checklist

---

## 7. Troubleshooting with Spaces

### 7.1 Agent Doesn't Know Framework Rules

**Problem:** Agent suggests skipping workflow states or merging without CODEOWNER approval.

**Solution:**
```markdown
@space_framework Load state machine rules (Rule 01) and CODEOWNER merge rule (Rule 06).

Remind me: What's the mandatory workflow for this work?
```

### 7.2 Agent Suggests Non-Standard Code Style

**Problem:** Agent suggests code style different from project standards.

**Solution:**
```markdown
@space_project Load code standards from Part 4 of copilot-instructions.md.

My project uses [specific style]. Does the code follow this?
```

### 7.3 State Transition Blocked

**Problem:** Can't move issue from In Progress → Done without PR/merge.

**Solution:**
```markdown
@space_framework Load state machine (20-rules/01-state-machine.md).

Story #42 is In Progress. What are the REQUIRED steps to move it to Done?
```

**Answer:** State machine requires: In Progress → In Review (PR) → Done (CODEOWNER merges)

---

## 8. Agent Workspace Management

### 8.1 Temp Files During Task Work

When agents work on tasks (analysis, planning, refactoring), they create temp files:

```
.context/tasks-space-42-add-auth__gh/
├── plan.md
├── analysis.json
├── test-evidence.md
└── review-checklist.md
```

**These are git-ignored per Rule 11.** Do NOT commit them.

### 8.2 Extracting Valuable Output

When agent work is complete:

```markdown
The analysis is in .context/tasks-space-42-add-auth__gh/

Summary for the team:
- Key findings
- Recommendations
- Action items
```

Copy the summary to an issue comment or PR description. Leave temp files local.

---

## 9. Best Practices

### 9.1 Always Load Context First

❌ **Bad:**
```markdown
[Role: Implementer]
Implement feature X
```

✅ **Good:**
```markdown
@space_framework Load context.
@space_project Load context.

[Role: Implementer]
Implement feature X
```

### 9.2 Reference Rules by Number

❌ **Bad:**
```markdown
Does this follow the rules?
```

✅ **Good:**
```markdown
Does this meet Rule 04 (Artifact Linking)?
Does this meet Rule 03 (Definition of Done)?
```

### 9.3 One Role per Prompt

❌ **Bad:**
```markdown
[Role: Implementer + Reviewer]
Implement and review Story #42
```

✅ **Good:**

First:
```markdown
[Role: Implementer]
Implement Story #42
```

Then:
```markdown
[Role: Reviewer]
Review PR #75
```

### 9.4 Explicit Constraints

❌ **Bad:**
```markdown
What should I do next?
```

✅ **Good:**
```markdown
I'm stuck on Story #42.

Issue:
- Acceptance criteria clear
- Tests written
- CI failing on linting

What's blocking me?
```

### 9.5 Link to Issues and PRs

❌ **Bad:**
```markdown
Review the code
```

✅ **Good:**
```markdown
Review PR #75 (implements Story #42)

Link: https://github.com/nsin08/my-project/pull/75
```

---

## 10. Example End-to-End Workflow

### Scenario: Implement User Authentication (Story #42)

**Day 1: Kickoff**

```markdown
@space_framework Load Implementer role.
@space_project Load tech stack and code patterns.

[Role: Implementer]

I'm assigned Story #42: Add user authentication

What's my first step?
```

Agent reads story, confirms acceptance criteria, guides setup.

**Day 1: Implementation**

```markdown
@space_project Load code patterns (authentication example).

[Role: Implementer]

Implementing authentication:
- Password hashing strategy?
- Token format?
- Session management approach?

What does the project use?
```

Agent provides project patterns and implementation guidance.

**Day 2: Tests & PR**

```markdown
@space_framework Load Definition of Done.

[Role: Implementer]

Ready to open PR. Do I meet Definition of Done?

- [x] Acceptance criteria met
- [x] Tests passing
- [x] No linting errors
- ? Evidence mapping format
```

Agent confirms DoD requirements and PR template format.

**Day 2: Code Review**

```markdown
@space_framework Load Reviewer role and Definition of Done.

[Role: Reviewer]

Review PR #75 (Story #42: User authentication)

Link: https://github.com/nsin08/my-project/pull/75
```

Agent reviews against DoD, provides approval or feedback.

**Day 3: Merge & Release**

```markdown
@space_framework Load CODEOWNER role.

[Role: CODEOWNER]

PR #75 approved and ready. Can I merge to main?

Checks:
- All reviews approved ✓
- CI passing ✓
- Definition of Done ✓
```

CODEOWNER merges. Issue auto-closes via `Closes #42` link.

---

## 11. Quick Reference

### Command Syntax

```markdown
@space_name [Load specific file or folder]

[Role: RoleName]

Task description with context
```

### Common Spaces to Reference

- `@space_framework` - Governance, rules, templates
- `@space_project` - Project patterns, tech stack, team
- `@space_test` - For testing/learning

### Key Files to Load

```markdown
# State machine questions
@space_framework Load 20-rules/01-state-machine.md

# Quality gates
@space_framework Load 20-rules/03-definition-of-done.md
@space_framework Load 20-rules/02-definition-of-ready.md

# Role guidance
@space_framework Load 10-roles/05-implementer.md
@space_framework Load 10-roles/06-reviewer.md

# Project setup
@space_project Load .github/copilot-instructions.md
```

---

## Summary

✅ **Spaces provide context** - No need to paste framework rules into every prompt  
✅ **Agents stay aligned** - Load rules first, then task  
✅ **One role per task** - Clear, focused agent work  
✅ **Temp files are local** - `.context/tasks-*/` keeps repos clean  
✅ **Explicit constraints** - Rules are enforced, not suggested  

**Ready to use agents!**

---

**Navigation:** [↑ Guides Home](00-index.md) | [↑ Framework Home](../README.md)
