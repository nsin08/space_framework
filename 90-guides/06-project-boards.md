# Guide: Project Boards + Operating Cadence (Phase A)

**Purpose:** Provide a minimal, tokenless GitHub Projects (v2) setup and operating cadence for SDLC + project management  
**Audience:** Project Managers, Tech Leads, Team Leads  
**Last Updated:** 2026-01-04  

---

## Overview

Phase A uses GitHub Projects as the operational command center. Labels are the source of truth for workflow state and artifact type.

**Source of truth:**
- Workflow state = `state:*` labels (Rule 01)
- Artifact type = `type:*` labels (Rule 12)

This guide focuses on a **tokenless** setup (no automation) so any team can adopt it in minutes.

---

## 1) Required Labels

Ensure the canonical label taxonomy exists in the repo:

- **Rule:** `20-rules/12-label-taxonomy.md`
- **Minimum labels:** `type:idea`, `type:epic`, `type:story`, `type:task`, plus `state:*` from Rule 01

---

## 2) Create the Project Board (10-15 min)

### Step 1: Create a new Project

- GitHub -> Your Org/Repo -> Projects -> New Project
- Template: **Board** (Kanban)
- Title: **SDLC Governance - [Project Name]**

### CLI alternative (optional)

You can create and manage Projects via GitHub CLI, but it requires extra auth scopes.

**Prerequisites:**
- `gh` authenticated with `project` and `read:project` scopes:
  - `gh auth refresh -h github.com -s project,read:project`
- Permission to create Projects for the owner you choose:
  - If you run `--owner <org>`, you must have permission to create Projects for that org.
  - If you run `--owner <your-user>`, you can create Projects under your user account.

**Create Project:**
```bash
gh project create --owner <org-or-user> --title "SDLC Governance - <project>"
```

**Link repo to Project:**
```bash
gh project link <project-number> --owner <org-or-user> --repo <owner>/<repo>
```

### Step 2: Add required fields

**Required fields (keep it minimal):**
- **State** (single select): `Idea`, `Approved`, `Ready`, `In Progress`, `In Review`, `Done`, `Released`
- **Type** (single select): `Idea`, `Epic`, `Story`, `Task`
- **Priority** (single select): `P0`, `P1`, `P2`, `P3`
- **Points** (number)

**Nice-to-have fields (optional):**
- **Phase** (single select): `Phase A`, `Phase B`
- **Sprint** (iteration)
- **Owner** (assignee)
- **Target Date** (date)

### Step 3: Create required views

**Required views:**
- **Kanban (By State):** grouped by `State`, filter: `is:open`
- **Backlog (Table):** columns: Title, Type, State, Priority, Points, Assignee

**Nice-to-have views (optional):**
- **Roadmap (Timeline):** grouped by `Phase` or `Target Date`
- **Blocked:** filter: `label:"state:blocked" OR label:"state:on-hold"`

### Step 4: Add the repo to the Project

- Project -> Settings -> **Linked repositories** -> Add your repo

---

## 3) How Labels Map to the Board

**Rule:** Labels drive the board, not the other way around.

- When a label changes (e.g., `state:ready`), the issue should move to the matching board column.
- Only one `state:*` label should exist at a time.
- Only one `type:*` label should exist at a time.

---

## 4) Operating Cadence (Phase A)

### Daily (15 min)

- Review `state:blocked` and `state:on-hold`
- Pull from `state:ready` into `state:in-progress`
- Ensure Story has:
  - Parent Epic linked
  - DoR checklist complete
  - Assigned owner

### Weekly Planning (30-60 min)

- Triage `state:approved` into `state:ready`
- Prioritize Stories (set Priority + Points)
- Confirm upcoming releases/targets

### Release Rhythm (per release)

- Verify Stories in `state:done` have PR evidence
- Confirm `state:released` applied after deployment
- Summarize evidence (PRs, checks, approvals) in release notes

---

## 5) Common Failure Modes (and Fixes)

- **Multiple state labels on one issue**  
  Fix: Keep exactly one `state:*` label.

- **Missing `type:*` label**  
  Fix: Apply one of `type:idea`, `type:epic`, `type:story`, `type:task`.

- **Board shows stale status**  
  Fix: Update the `state:*` label (labels are the source of truth).

- **Story without Epic parent**  
  Fix: Add `Parent: #<epic-id>` in the Story body.

---

## 6) What This Guide Does NOT Do (Phase A)

- No Projects API automation (tokenless by design).
- No external BI dashboards.
- No auditor-grade evidence exports (Phase B).

---

## Quick Checklist

- [ ] Canonical labels exist (Rule 12)
- [ ] Project created and linked to repo
- [ ] Required fields and views added
- [ ] Team understands labels drive board state

---

**Related:** [Rule 01](../20-rules/01-state-machine.md) | [Rule 12](../20-rules/12-label-taxonomy.md) | [Project Initialization](04-project-initialization.md)
