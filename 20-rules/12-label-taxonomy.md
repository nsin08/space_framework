# Rule 12: Label Taxonomy

**Purpose:** Define the canonical label set used by space_framework for workflow state, artifact types, and operational tracking.

**Enforcement:** Partial (70-enforcement/15-labeling-standard.yml). This rule is primarily to prevent label drift across projects.

---

## Summary

- `state:*` labels represent workflow state and are the source of truth for the state machine (Rule 01).
- `type:*` labels represent the artifact type (Idea/Epic/Story/Task) and are required for triage and enforcement.
- Projects (GitHub Projects v2) should use views/filters based on these labels in Phase A (tokenless setup).

## Canonical Labels

### 1) State Labels (Workflow)

These labels represent the workflow state machine. Exactly one `state:*` label should be present on an Issue at any time.

**Primary states (Rule 01):**

- `state:idea`
- `state:approved`
- `state:ready`
- `state:in-progress`
- `state:in-review`
- `state:done`
- `state:released`

**Auxiliary states:**

- `state:blocked` (work is blocked; later returns to `state:ready` or `state:in-progress`)
- `state:on-hold` (PM pauses work)
- `state:rejected` (terminal)

### 2) Type Labels (Artifact)

These labels describe what the Issue represents. Exactly one `type:*` label should be present on an Issue.

**Required:**

- `type:idea`
- `type:epic`
- `type:story`
- `type:task`

**Optional (if your org uses them):**

- `type:bug`
- `type:question`

## Rules

### Rule A: Labels are state

Per **Rule 01** (State Machine): workflow state is represented by `state:*` labels. Skipping or inventing states is not allowed.

### Rule B: Exactly one `type:*` and one `state:*`

- Issues MUST have exactly one `type:*` label.
- Issues MUST have exactly one `state:*` label (except for special terminal cases or migration).

### Rule C: Where state labels come from

- `type:idea` issues SHOULD start with `state:idea` (template sets this).
- `type:epic` issues SHOULD start with `state:approved` (template sets this once an Idea is approved).
- `type:story` and `type:task` issues SHOULD have their `state:*` label applied by the workflow owner (typically PM when DoR is satisfied), not blindly by templates.

## GitHub Projects (Phase A Guidance)

Use labels to drive the board:

- Kanban columns map 1:1 to `state:*` labels.
- Filters and groupings use `type:*` labels.
- "Blocked" can be a dedicated view filter for `state:blocked` and/or `state:on-hold`.

**Note:** Creating/managing GitHub Projects via GitHub CLI requires additional auth scopes (`project`, `read:project`) and appropriate permissions for the target owner.

## Label Setup Checklist (New Repo)

Create labels in a downstream repo (example using GitHub CLI):

```bash
gh label create "type:idea" --description "Idea work item" --color "fbca04"
gh label create "type:epic" --description "Epic work item" --color "5319e7"
gh label create "type:story" --description "Story work item" --color "1d76db"
gh label create "type:task" --description "Task work item" --color "bfd4f2"

gh label create "state:idea" --description "Workflow state: idea" --color "c2e0c6"
gh label create "state:approved" --description "Workflow state: approved" --color "0e8a16"
gh label create "state:ready" --description "Workflow state: ready" --color "0052cc"
gh label create "state:in-progress" --description "Workflow state: in progress" --color "fbca04"
gh label create "state:in-review" --description "Workflow state: in review" --color "5319e7"
gh label create "state:done" --description "Workflow state: done" --color "0e8a16"
gh label create "state:released" --description "Workflow state: released" --color "24292e"

gh label create "state:blocked" --description "Workflow state: blocked" --color "b60205"
gh label create "state:on-hold" --description "Workflow state: on hold" --color "d4c5f9"
gh label create "state:rejected" --description "Workflow state: rejected" --color "ffffff"
```

---

**Rule ID:** 12-LABEL-TAXONOMY  
**Severity:** MANDATORY (for adopters)  
**Navigation:** [Rules Index](00-index.md) | [← Rule 11](11-file-organization.md)

