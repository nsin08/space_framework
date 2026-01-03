# Prompt: Initialize New Project with space_framework

**Purpose:** Copy-paste prompt for bootstrapping a new project with space_framework governance  
**Audience:** Tech Leads, DevOps, Project Managers  
**Last Updated:** 2026-01-03

---

## How to Use This Document

1. **Gather these 6 pieces of information:**
   - Project name (e.g., "auth-service")
   - GitHub repository URL
   - Primary programming language
   - CODEOWNER GitHub handle (@username)
   - Tech Lead GitHub handle (@username)
   - PM GitHub handle (@username)

2. **Pick a role** (who's initializing):
   - DevOps → use [DevOps prompt](#devops-initialization)
   - Tech Lead → use [Tech Lead prompt](#tech-lead-initialization)
   - Project Manager → use [PM prompt](#pm-initialization)
   - Architect → use [Architect prompt](#architect-initialization)

3. **Copy the appropriate prompt below**

4. **Fill in the bracketed placeholders** with your actual project details

5. **Paste into Copilot Chat and run**

6. **Human reviews output** and commits to repo

---

## DevOps Initialization

**Role:** Infrastructure, deployments, local setup  
**Expected output:** `.github/copilot-instructions.md` with verified setup commands

```markdown
@space_framework Load: 10-roles/00-shared-context.md and 10-roles/07-devops.md

[Role: DevOps]

Task: Initialize [PROJECT_NAME] with space_framework

**Project Details:**
- Name: [PROJECT_NAME]
- Repository: [GITHUB_URL]
- Primary Language: [Python / Go / TypeScript / Java]
- CODEOWNER: @[CODEOWNER_GITHUB]
- Tech Lead: @[TECH_LEAD_GITHUB]
- PM: @[PM_GITHUB]

**Actions:**

1. Review [COPILOT-INSTRUCTIONS-TEMPLATE-V2.md](https://raw.githubusercontent.com/nsin08/space_framework/main/COPILOT-INSTRUCTIONS-TEMPLATE-V2.md) from space_framework

2. Create `.github/copilot-instructions.md` by:
   - Copying V2 template
   - Filling Sections 1, 2, 10 with details above
   - Filling Section 3 with ACTUAL setup steps for THIS project:
     - Clone command
     - Install/build command
     - Test running command
     - Local development command
     - Linting/formatting command

3. Create `.context/project.md` with:
   - Project name and description
   - Link to copilot-instructions.md
   - Blank checklist for discovery phases

4. Update `.gitignore` to include:
   ```
   # Agent workspace
   .context/tasks-*/
   .context/reports/
   ```

5. Create GitHub branch protection rules for main/master:
   - Require code review before merge
   - Require CODEOWNER approval
   - Require CI checks passing
   - Dismiss stale reviews

**Constraints:**
- Section 3 must have TESTED, ACTUAL commands (not templates)
- All CODEOWNER, Tech Lead, PM handles must be valid GitHub @usernames
- No copying framework rules into project (always use @space_framework references)

**Output:**
- `.github/copilot-instructions.md` (ready to commit)
- `.context/project.md` (blank, ready for agent discoveries)
- Updated `.gitignore`
- Brief verification: "Setup steps tested locally for [PROJECT_NAME]"

**Evidence:**
- Screenshot or log showing tests passing locally
- Confirmation of branch protection rules
```

---

## Tech Lead Initialization

**Role:** Architecture, feasibility, story validation  
**Expected output:** `.github/copilot-instructions.md` with code standards and architecture patterns

```markdown
@space_framework Load: 10-roles/00-shared-context.md and 10-roles/04-architect.md

[Role: Architect]

Task: Initialize [PROJECT_NAME] with space_framework

**Project Details:**
- Name: [PROJECT_NAME]
- Repository: [GITHUB_URL]
- Primary Language: [Python / Go / TypeScript / Java]
- CODEOWNER: @[CODEOWNER_GITHUB]
- Tech Lead: @[TECH_LEAD_GITHUB]
- PM: @[PM_GITHUB]

**Actions:**

1. Review [COPILOT-INSTRUCTIONS-TEMPLATE-V2.md](https://raw.githubusercontent.com/nsin08/space_framework/main/COPILOT-INSTRUCTIONS-TEMPLATE-V2.md) from space_framework

2. Create `.github/copilot-instructions.md` by:
   - Copying V2 template
   - Filling Sections 1, 2, 5, 10 with project details
   - Section 4: Document ACTUAL project structure (explore repo, map directories)
   - Section 5: Document code standards IN USE:
     - Actual code formatter (black? prettier? gofmt?)
     - Actual linter (flake8? eslint? golangci-lint?)
     - Naming conventions seen in codebase
     - Docstring/comment style used
     - Test framework in use
     - Error handling patterns observed

3. Create `.context/project.md` with:
   - Architecture overview (components, boundaries, data flow)
   - Key design decisions and rationale
   - Known tech debt or limitations
   - Discovery checklist (leave blank)

4. Document architecture patterns:
   - How are APIs structured? (REST endpoints? gRPC? GraphQL?)
   - How is data accessed? (ORM? queries? repository pattern?)
   - How is business logic organized? (services? use cases?)
   - How are dependencies managed? (injection? factories?)

**Constraints:**
- Section 4 must reflect ACTUAL file structure, not idealized
- Section 5 must document observed patterns, not aspirational practices
- No guessing; explore the codebase first
- Document why decisions were made, not just what they are

**Output:**
- `.github/copilot-instructions.md` (ready to commit)
- `.context/project.md` with architecture notes
- Evidence: "Architecture documented for [PROJECT_NAME]; file structure verified"
```

---

## PM Initialization

**Role:** Prioritization, work assignment, workflow governance  
**Expected output:** `.github/copilot-instructions.md` with communication norms and team contacts

```markdown
@space_framework Load: 10-roles/00-shared-context.md and 10-roles/03-project-manager.md

[Role: Project Manager]

Task: Initialize [PROJECT_NAME] with space_framework

**Project Details:**
- Name: [PROJECT_NAME]
- Repository: [GITHUB_URL]
- Primary Language: [Python / Go / TypeScript / Java]
- CODEOWNER: @[CODEOWNER_GITHUB]
- Tech Lead: @[TECH_LEAD_GITHUB]
- PM: @[PM_GITHUB]

**Actions:**

1. Review [COPILOT-INSTRUCTIONS-TEMPLATE-V2.md](https://raw.githubusercontent.com/nsin08/space_framework/main/COPILOT-INSTRUCTIONS-TEMPLATE-V2.md) from space_framework

2. Create `.github/copilot-instructions.md` by:
   - Copying V2 template
   - Filling Sections 1, 2, 6, 10 with project details
   - Section 6: Role entry points (ensure clear for Implementer, Reviewer, DevOps roles)
   - Section 10: Complete team contact table with:
     - All GitHub handles (valid @usernames)
     - Role clarity (who approves what?)
     - Availability windows (async or synchronous team?)

3. Create `.context/project.md` with:
   - Team structure and responsibilities
   - Communication norms (Slack? Email? GitHub Issues only?)
   - Review SLA expectations (24h? 4h?)
   - Deployment schedule (continuous? weekly?)
   - Release cadence expectations

4. Document governance:
   - How are Epics created? (client input? team brainstorm?)
   - How are Stories prioritized? (velocity? priorities?)
   - How often are standups? (daily? weekly?)
   - How are blockers escalated?

**Constraints:**
- All GitHub handles must be verified (check they exist)
- Section 10 must include ALL team members who interact with issues/PRs
- Communication rules must be realistic (don't mandate daily standups if team is async)
- Avoid aspirational rules; document actual current practices

**Output:**
- `.github/copilot-instructions.md` (ready to commit)
- `.context/project.md` with team and communication notes
- Evidence: "Team contacts verified; communication norms documented for [PROJECT_NAME]"
```

---

## Architect Initialization (Deep Dive)

**Role:** Design validation, system boundaries, integration patterns  
**Expected output:** `.github/copilot-instructions.md` + detailed architecture doc

```markdown
@space_framework Load: 10-roles/00-shared-context.md and 10-roles/04-architect.md

[Role: Architect]

Task: Deep-dive initialization of [PROJECT_NAME] with space_framework

**Project Details:**
- Name: [PROJECT_NAME]
- Repository: [GITHUB_URL]
- Primary Language: [Python / Go / TypeScript / Java]
- CODEOWNER: @[CODEOWNER_GITHUB]
- Tech Lead: @[TECH_LEAD_GITHUB]
- PM: @[PM_GITHUB]

**Actions:**

1. Create `.github/copilot-instructions.md` (following V2 template)

2. Create `.context/project.md` with deep architectural analysis:

   a) **System Architecture**
      - Components and their responsibilities
      - Service boundaries and interfaces
      - Data flow between components
      - External dependencies

   b) **Technology Decisions**
      - Why this language?
      - Why this framework/runtime?
      - Why this database?
      - Why this infrastructure?

   c) **Design Patterns**
      - How is the application structured? (MVC? Layered? Hexagonal?)
      - How do components communicate?
      - How is configuration managed?
      - How is state persisted?

   d) **Non-Functional Requirements**
      - Performance expectations (latency? throughput?)
      - Scalability needs (concurrent users? data volume?)
      - Availability requirements (uptime SLA?)
      - Security constraints (encryption? auth?)

   e) **Known Technical Debt**
      - What should be refactored?
      - What shortcuts were taken?
      - What's deprecated and needs replacement?

   f) **Integration Points**
      - How does this service integrate with others?
      - What contracts exist (APIs, events, databases)?
      - What are external service dependencies?

3. Create ARCHITECTURE.md in repo root (if it doesn't exist) with:
   - System diagram (ASCII or link to Miro/Figma)
   - Component descriptions
   - Design decisions and rationale
   - Integration patterns
   - Testing strategy overview

**Constraints:**
- Base documentation on ACTUAL codebase, not wishful thinking
- Document existing patterns, not ideal patterns
- Explain trade-offs (why this approach instead of that?)
- Note areas of uncertainty ("TBD", "needs investigation")

**Output:**
- `.github/copilot-instructions.md` (ready to commit)
- `.context/project.md` with full architecture analysis
- ARCHITECTURE.md in repo root
- Evidence: "Architecture documented and verified for [PROJECT_NAME]"
```

---

## Merged Initialization (All Roles)

**Use if:** Single agent initializes everything (common in small teams)

```markdown
@space_framework Load: 10-roles/00-shared-context.md, 10-roles/04-architect.md, 10-roles/07-devops.md, 10-roles/03-project-manager.md

[Role: Full Initialization]

Task: Complete initialization of [PROJECT_NAME] with space_framework

**Project Details:**
- Name: [PROJECT_NAME]
- Repository: [GITHUB_URL]
- Primary Language: [Python / Go / TypeScript / Java]
- CODEOWNER: @[CODEOWNER_GITHUB]
- Tech Lead: @[TECH_LEAD_GITHUB]
- PM: @[PM_GITHUB]

**Actions (execute in order):**

1. **DevOps phase:**
   - Clone repo and run setup locally
   - Test all development commands
   - Document actual setup steps in Section 3

2. **Architect phase:**
   - Map file structure → Section 4
   - Document code patterns → Section 5
   - Document architecture in `.context/project.md`

3. **Tech Lead phase:**
   - Identify linting/formatting tools
   - Identify test framework
   - Document code standards in Section 5
   - Document design decisions in `.context/project.md`

4. **PM phase:**
   - Verify all GitHub handles
   - Complete Section 10 (team contacts)
   - Document communication norms in `.context/project.md`

**Deliverables:**
- `.github/copilot-instructions.md` (complete and tested)
- `.context/project.md` (architecture + team notes)
- Updated `.gitignore`
- Branch protection rules configured
- GitHub Actions status checks configured (if they exist)

**Output:**
- All files committed
- Verification: "Full framework initialization complete for [PROJECT_NAME]"
```

---

## What Happens Next

After initialization, teams proceed with:

1. **Day 1-3:** First Stories opened in `state:idea`
2. **Week 1:** Agents discover patterns and update `.context/project.md`
3. **Week 2-3:** Patterns stabilize; humans review and update `.github/copilot-instructions.md`
4. **Week 4+:** Governance is established; agents follow patterns automatically

---

## Validation Checklist

**After running initialization, verify:**

- [ ] `.github/copilot-instructions.md` exists and is complete
- [ ] All 6 placeholders in Section 2 are filled
- [ ] Section 3 has TESTED, ACTUAL setup commands (not templates)
- [ ] Section 10 has valid GitHub handles (not guesses)
- [ ] `.context/project.md` exists with initial structure
- [ ] `.gitignore` includes `.context/tasks-*/` and `.context/reports/`
- [ ] Branch protection rules are configured
- [ ] Repository is committed and pushed
- [ ] Copilot Chat loads the file when asked about project

---

## Troubleshooting

### "Copilot doesn't load my instructions"

**Solution:**
1. Make sure file is at `.github/copilot-instructions.md` (not `.github/copilot-instruction.md` or other variation)
2. Make sure it's committed and pushed (not just local)
3. Close VS Code completely and reopen
4. Ask Copilot a project-specific question (it may not load for generic questions)

### "Setup commands don't work when I try them"

**Solution:**
- DevOps agent should have tested locally before committing
- Review agent's actual test output (should include success confirmation)
- Update Section 3 with corrected commands
- Re-test before committing update

### "We don't know the primary language yet"

**Solution:**
- Pick your best guess for now
- Update `.github/copilot-instructions.md` when you decide
- This rarely needs to change mid-project

---

## Related Documents

- **Template:** [COPILOT-INSTRUCTIONS-TEMPLATE-V2.md](../COPILOT-INSTRUCTIONS-TEMPLATE-V2.md)
- **Guide:** [90-guides/04-project-initialization.md](04-project-initialization.md)
- **Framework Rules:** [20-rules/](../20-rules/)
- **Agent Roles:** [10-roles/](../10-roles/)
- **Copilot Spaces:** [90-guides/05-copilot-spaces-agents.md](05-copilot-spaces-agents.md)

---

**Framework Home:** [README.md](../README.md)  
**Last Updated:** 2026-01-03
