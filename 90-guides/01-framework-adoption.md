# Guide: Framework Adoption (New or Existing Repo)

**Purpose:** Adopt `space_framework` governance in any repository (new or existing)  
**Audience:** Repo admins, PMs, Tech Leads, DevOps, CODEOWNERS  
**Outcome:** Copilot instructions + templates + enforcement workflows installed, and required GitHub settings applied

---

## What This Sets Up

**In the target repo:**

- `.github/copilot-instructions.md` (agent awareness + how to load framework context)
- Issue templates: `.github/ISSUE_TEMPLATE/*` (Idea/Epic/Story/Task + DoR/DoD)
- PR template: `.github/pull_request_template.md`
- Enforcement workflows: `.github/workflows/*.yml` (copied from `70-enforcement/`)
- `.gitignore` updated for Rule 11 context hygiene
- Committed context docs: `.context/project/README.md`, `.context/sprint/README.md`
- GitHub labels created (Rule 12)
- `.github/CODEOWNERS` + branch protection configured (Rule 06)

**What cannot be installed by file copy:**

- Branch protection rules (must be configured in GitHub settings by an admin)

---

## Copilot Spaces (Optional, Recommended)

Use a two-space model:

- `space_framework`: points to `nsin08/space_framework` (governance source of truth)
- `space_project`: points to your target repo (project context)

Prompt pattern:

```markdown
@space_framework Load governance rules
@space_project Load project context

[Role: Implementer]
Task: Implement Story #123
```

---

## Key Framework References (what agents should load)

- **Roles:** `10-roles/` (start with `10-roles/00-shared-context.md`)
- **Rules:** `20-rules/` (Rule 01, 04, 06, 07, 08, 10, 11, 12)
- **Templates:** `50-templates/`
- **Enforcement:** `70-enforcement/` (copy workflows into the target repo)

---

## Option A (Recommended): Install via Script (local clone)

1. Clone `space_framework` locally.
2. Run:

```bash
python scripts/install_framework.py --source-root /path/to/space_framework --repo-root /path/to/target-repo
```

Then continue with:

- Rule 11: Context hygiene
- Rule 12: Labels
- Rule 06: CODEOWNERS + branch protection

---

## Option B: Install Manually (no local framework clone)

Copy these from the framework repo into the target repo:

- `COPILOT-INSTRUCTIONS-TEMPLATE.md` -> `.github/copilot-instructions.md`
- `50-templates/*.md` -> `.github/ISSUE_TEMPLATE/*.md`
- `50-templates/05-pull-request.md` -> `.github/pull_request_template.md`
- `70-enforcement/*.yml` -> `.github/workflows/*.yml`

---

## Option C: One-Shot Copilot Prompt (in the target repo)

Paste this into Copilot Chat in the target repo (human reviews output before committing):

```markdown
Adopt the `space_framework` governance model in this repository (new or existing).

Source of truth: https://github.com/nsin08/space_framework

GOAL: after this setup, this repo enforces space_framework rules via GitHub Actions + branch protection.

DO ALL OF THE FOLLOWING (do not omit steps). If something cannot be automated (e.g., GitHub UI settings), output exact commands or a checklist.

INPUTS (fill in):

- Project name: [PROJECT_NAME]
- Repo URL: [REPO_URL]
- Primary language: [LANGUAGE]
- CODEOWNER: @[CODEOWNER]
- Tech Lead: @[TECH_LEAD]
- PM: @[PM]

1. CREATE/UPDATE `.github/copilot-instructions.md`

   - Copy from `COPILOT-INSTRUCTIONS-TEMPLATE.md` in the framework repo.
   - Replace placeholders with inputs above.
   - Ensure Rule 11 taxonomy is exactly:
     - Committed: `.context/project/`, `.context/sprint/`
     - Git-ignored: `.context/temp/`, `.context/issues/`, `.context/reports/`

2. CREATE `.github/CODEOWNERS` (minimum viable; use placeholders if unknown):

   - `* @[CODEOWNER]`
   - `/.github/ @[CODEOWNER]`

3. CREATE/UPDATE `.gitignore` to include Rule 11 ignores (append if missing):

   - `.context/temp/`
   - `.context/issues/`
   - `.context/reports/`

4. CREATE committed context docs:

   - `.context/project/README.md` (purpose, key links, ADR index placeholder)
   - `.context/sprint/README.md` (cadence, naming convention)

5. CREATE issue templates in `.github/ISSUE_TEMPLATE/` by copying EXACT files from `50-templates/`:

   - `01-idea.md`
   - `02-epic.md`
   - `03-story.md`
   - `04-task.md`
   - `05-dor-checklist.md`
   - `06-dod-checklist.md`
   - `07-feature-request.md`

6. CREATE PR template:

   - `.github/pull_request_template.md` copied from `50-templates/05-pull-request.md`

7. INSTALL ALL enforcement workflows into `.github/workflows/` by copying these EXACT files from `70-enforcement/`:

   - `01-enforce-state-machine.yml`
   - `02-enforce-artifact-linking.yml`
   - `03-enforce-approval-gates.yml`
   - `04-audit-logger.yml`
   - `05-security-gate.yml`
   - `06-pr-validation.yml`
   - `07-issue-validation.yml`
   - `08-branch-protection.yml`
   - `09-code-quality.yml`
   - `10-release-automation.yml`
   - `11-security-checks.yml`
   - `12-epic-story-tracking.yml`
   - `13-definition-of-ready.yml`
   - `14-definition-of-done.yml`
   - `15-labeling-standard.yml`
   - `16-commit-lint.yml`
   - `17-file-organization.yml`

8. OUTPUT a `gh` CLI command block to create Rule 12 labels (state/type/priority/role) if missing.

9. OUTPUT branch protection setup for `main` (admin action required):

   - Require PRs before merge
   - Require Code Owner reviews
   - Required approvals (>=1)
   - Require status checks to pass (strict)
   - Block direct pushes
   - If possible, provide an optional `gh api` command to configure this.

10. OUTPUT a verification checklist + expected file tree so a human can confirm the setup is complete.
```

---

## Rule 11: Context Hygiene (Temp vs Durable)

**Classification (where files go):**

- **Agent-created default:** `.context/temp/` (drafts, scratch, logs) — git-ignored
- **Issue-related:** `.context/issues/{repo}-{issue}-{slug}__gh/` — git-ignored
- **Sprint-related:** `.context/sprint/` — committed
- **Project-related:** `.context/project/` — committed
- **Generated reports:** `.context/reports/` — git-ignored

---

## Optional Rule 13 setup for GitHub workflow integration

The Python installer skips workflow 18. Install it separately after configuring reviewer routing.

### 1. Install Enforcement Workflow

Copy to your repository:

```bash
cp 70-enforcement/18-github-workflow.yml <target-repo>/.github/workflows/github-workflow.yml
```

### 2. Create CODEOWNERS File

Create `.github/CODEOWNERS` in your repository:

```
# Default owner for everything
* @your-codeowner-username

# Documentation
/docs/ @tech-writer

# Backend API
/src/api/ @backend-lead @reviewer-username

# Infrastructure & CI/CD
/.github/ @devops-username @codeowner-username
/deploy/ @devops-username
/infra/ @devops-username

# Security-sensitive
/security/ @security-lead @pentester-username
/auth/ @security-lead
```

### 3. Configure Branch Protection (GitHub Settings)

Navigate to: `Settings` → `Branches` → `Add rule`

**For `main` branch:**

- Pattern: `main`
- ☑ Require a pull request before merging
- ☑ Require approvals: `2`
- ☑ Require review from Code Owners
- ☑ Dismiss stale pull request approvals when new commits are pushed
- ☑ Require status checks to pass before merging
- ☑ Require branches to be up to date before merging
- ☑ Do not allow bypassing the above settings

**For `develop` branch:**

- Pattern: `develop`
- ☑ Require a pull request before merging
- ☑ Require approvals: `1`
- ☑ Require status checks to pass before merging

### 4. Customize Auto-Reviewer Assignment (Optional)

Edit `.github/workflows/github-workflow.yml` around line 230-250:

```yaml
# Replace placeholders with your team's GitHub usernames
if (hasSecurityFiles) {
reviewers.add('your-pentester-username');
}
reviewers.add('your-architect-username');
reviewers.add('your-reviewer-username');
```

### 5. Set Up GitHub Project (Optional)

**Create Project:**

1. Go to repository → Projects → New project
2. Choose "Board" layout
3. Name: "Team Board" or "Sprint Backlog"

**Create Columns:**

- 📋 Backlog (`state:idea`, `state:approved`)
- ✅ Ready (`state:ready`)
- 🚧 In Progress (`state:in-progress`)
- 👀 In Review (`state:in-review`)
- ✅ Done (`state:done`)
- 🚀 Released (`state:released`)
- 🚫 Blocked (`state:blocked`, `state:on-hold`)

**Set Up Automation:**

- Column settings → Manage automation
- "When state:ready label is added" → Move to Ready column
- "When state:in-progress label is added" → Move to In Progress column
- "When state:in-review label is added" → Move to In Review column
- "When state:done label is added" → Move to Done column
- "When state:released label is added" → Move to Released column

### 6. Configure Merge Settings

Navigate to: `Settings` → `General` → `Pull Requests`

- ☑ Allow squash merging (REQUIRED)
- ☐ Allow merge commits (per Rule 13: squash-only)
- ☐ Allow rebase merging (optional, but squash preferred)
- ☑ Automatically delete head branches

### 7. Test the Workflow

**Create a test Issue:**

```bash
gh issue create --title "Test: Rule 13 workflow" --label "type:task,state:idea"
```

**Verify automation:**

1. Add `state:approved` label → Check for auto-comment
2. Add `state:ready` label → Check for PM notification
3. Assign yourself → Check for implementation checklist
4. Open a test PR → Check auto-reviewer assignment + state transition
5. Merge PR → Check Issue transitions to `state:done`

---

## Verify Enforcement Is Active

In the target repo:

- Open a PR and confirm the copied workflows run in `.github/workflows/`.
- Confirm the PR cannot merge without required reviews and checks (branch protection).
- Confirm file-placement rules are enforced by `17-file-organization.yml` and Rule 11.

---

## Branch Protection Rules (Checkbox Mapping)

These map to GitHub branch protection / ruleset options. Use bypass/override for `@nsin08` only.

**Global**

- **Bypass list / override actors:** `@nsin08` only

**main (production)**

- Block force pushes: ✅
- Block deletions: ✅
- Require PR before merging: ✅
- Required approvals: ✅ `2`
- Require review from CODEOWNERS: ✅
- Dismiss stale approvals: ✅
- Require branches to be up to date before merging: ✅
- Require status checks: ✅ `build`, `tests`, `lint`, `security`
- Restrict who can push: ✅ maintainers only
- Allow merge queue: optional
- Require linear history (no merge commits): ✅

**develop (integration)**

- Block force pushes: ✅
- Block deletions: optional
- Require PR before merging: ✅
- Required approvals: ✅ `1`
- Require review from CODEOWNERS: optional
- Dismiss stale approvals: ✅
- Require branches to be up to date before merging: ✅
- Require status checks: ✅ `build`, `unit`, `lint`
- Restrict who can push: ✅ maintainers/seniors
- Require linear history: optional

**release/\* (stabilization)**

- Block force pushes: ✅
- Block deletions: ✅
- Require PR before merging: ✅
- Required approvals: ✅ `2`
- Require review from CODEOWNERS: optional
- Dismiss stale approvals: ✅
- Require branches to be up to date before merging: ✅
- Require status checks: ✅ full test suite
- Restrict who can push: ✅ release managers only
- Require linear history: optional

**hotfix/\* (emergency)**

- Block force pushes: ✅
- Block deletions: ✅
- Require PR before merging: ✅
- Required approvals: ✅ `1` (incident only)
- Require branches to be up to date before merging: ✅
- Require status checks: ✅ `build`, `tests`
- Restrict who can push: ✅ maintainers only
- **Process rule:** back-merge to `develop` is mandatory

**feature/\* (dev branches)**

- Direct pushes allowed: ✅
- Force push allowed: ✅
- No protections on feature branches: ✅
- **Process rule:** all merges go via PR into `develop`

**Merge method (repo setting; not branch protection)**

- Allow merge commits: ❌
- Allow squash merging: ✅
- Allow rebase merging: ✅
