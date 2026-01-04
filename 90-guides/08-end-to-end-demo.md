# Guide: End-to-End Demo (Phase A)

**Purpose:** Show a complete workflow from Idea to Release using this repo as the demo target  
**Audience:** PMs, Tech Leads, Contributors  
**Last Updated:** 2026-01-04  

---

## Overview

This walkthrough demonstrates the Phase A SDLC flow using GitHub Issues, labels, and a PR.
It is a documented walkthrough (lower friction) and uses this repository as the demo target.

**Dependencies:** Story #3 (board recipe) and Story #6 (label taxonomy).

---

## Prerequisites

- `gh` CLI authenticated for repo access: `gh auth status`
- Local clone of this repo with a clean working tree
- Canonical labels from Rule 12 are present (`type:*`, `state:*`)
- Project board created (see `90-guides/06-project-boards.md`)

---

## Demo Scenario

Add a minimal health endpoint in the repo for demonstration only.

**Artifact Flow (actual IDs):**
```
Idea #16 (Health endpoint)
  -> Epic #16 (Observability features)
  -> Story #17 (GET /health)
  -> PR #18
  -> Release v0.2.0
```

This is intentionally small and self-contained.

---

## Step 1: Create an Idea

```bash
gh issue create --repo nsin08/space_framework --title "Add health endpoint for basic service checks" --label "type:idea" --label "state:idea"
```

**Expected Output (record evidence):**
- Issue number returned by the CLI
- `state:idea` label visible on the Issue

**Note:** The JSON below captures the created Issue URL; labels changed in Step 2.

**Evidence (gh JSON):**
```bash
gh issue view 16 --repo nsin08/space_framework --json number,title,url
```
```json
{
  "number": 16,
  "title": "Add health endpoint for basic service checks",
  "url": "https://github.com/nsin08/space_framework/issues/16"
}
```

---

## Step 2: Promote to Epic

```bash
gh issue edit 16 --repo nsin08/space_framework --remove-label "state:idea" --add-label "state:approved" --add-label "type:epic" --title "Health and Observability Features"
```

**Expected Output (record evidence):**
- Issue title updated to Epic
- Labels include `type:epic` and `state:approved`

**Evidence (gh JSON):**
```bash
gh issue view 16 --repo nsin08/space_framework --json number,title,labels,state,url
```
```json
{
  "number": 16,
  "title": "Health and Observability Features",
  "state": "OPEN",
  "labels": [
    { "name": "type:epic" },
    { "name": "state:approved" }
  ],
  "url": "https://github.com/nsin08/space_framework/issues/16"
}
```

---

## Step 3: Create a Story (Definition of Ready)

```bash
gh issue create --repo nsin08/space_framework --title "Implement GET /health endpoint" --label "type:story" --label "state:ready" --body "Parent: #16\n\n## Acceptance Criteria\n- Minimal health endpoint returns 200 with a simple JSON payload\n- PR links to this Story\n- Evidence mapping included in PR\n\n## Test Approach\n- Manual curl or local run\n\n## Dependencies\n- None"
```

**Expected Output (record evidence):**
- Story created with `type:story` and `state:ready`
- Parent Epic link present in body

**Evidence (gh JSON):**
```bash
gh issue view 17 --repo nsin08/space_framework --json number,title,body,url
```
```json
{
  "number": 17,
  "title": "Implement GET /health endpoint",
  "body": "Parent: #16\n\n## Acceptance Criteria\n- Minimal health endpoint returns 200 with a simple JSON payload\n- PR links to this Story\n- Evidence mapping included in PR\n\n## Test Approach\n- Manual curl or local run\n\n## Dependencies\n- None",
  "url": "https://github.com/nsin08/space_framework/issues/17"
}
```

---

## Step 4: Start Work (Single State Label)

```bash
gh issue edit 17 --repo nsin08/space_framework --remove-label "state:ready" --add-label "state:in-progress"
```

**Expected Output (record evidence):**
- Story has exactly one `state:*` label (`state:in-progress`)

**Note:** The JSON below shows the current label (`state:released`) after Step 7.

**Evidence (gh JSON):**
```bash
gh issue view 17 --repo nsin08/space_framework --json number,labels
```
```json
{
  "number": 17,
  "labels": [
    { "name": "type:story" },
    { "name": "state:released" }
  ]
}
```

---

## Step 5: Implement Feature (Demo-Only)

Create a throwaway branch and implement the minimal endpoint for demo purposes.
Keep the change small and clearly labeled as demo-only in the PR description.

```bash
git switch -c demo/health-endpoint
# implement minimal endpoint (demo-only)
git add scripts/health_endpoint_demo.py
git commit -m "feat(story-17): add demo health endpoint"
```

---

## Step 6: Open PR (Evidence Mapping)

```bash
gh pr create --repo nsin08/space_framework --title "feat: add demo health endpoint" --body "Closes #17\n\n## Evidence Mapping\n| Criterion | Evidence | Location |\n| --- | --- | --- |\n| Health endpoint returns 200 | Manual test output | scripts/health_endpoint_demo.py |\n| PR links to Story | PR body | Closes #17 |\n| Demo-only scope | Script docstring | scripts/health_endpoint_demo.py |\n\n## Test Output\nRun:\n- python scripts/health_endpoint_demo.py\n- curl http://127.0.0.1:8000/health"
```

**Expected Output (record evidence):**
- PR URL
- PR body includes evidence mapping

**Evidence (gh JSON):**
```bash
gh pr view 18 --repo nsin08/space_framework --json number,title,url,body,mergeStateStatus
```
```json
{
  "number": 18,
  "title": "feat: add demo health endpoint",
  "url": "https://github.com/nsin08/space_framework/pull/18",
  "mergeStateStatus": "UNKNOWN",
  "body": "## Description\nAdds a demo-only health endpoint script for the Phase A walkthrough.\n\nCloses #17\n\n## Evidence Mapping\n| Criterion | Evidence | Location |\n| --- | --- | --- |\n| Health endpoint returns 200 | Manual curl output | scripts/health_endpoint_demo.py |\n| PR links to Story | PR body | Closes #17 |\n| Demo-only scope | Script docstring | scripts/health_endpoint_demo.py |\n\n## Test Output\nRun:\n- python scripts/health_endpoint_demo.py\n- curl http://127.0.0.1:8000/health"
}
```

---

## Step 7: Review, Merge, and Release

```bash
gh issue edit 17 --repo nsin08/space_framework --remove-label "state:in-progress" --add-label "state:in-review"
gh pr merge 18 --repo nsin08/space_framework --squash --delete-branch
gh issue edit 17 --repo nsin08/space_framework --remove-label "state:in-review" --add-label "state:done"
gh release create v0.2.0 --repo nsin08/space_framework --notes "Demo release: health endpoint walkthrough"
gh issue edit 17 --repo nsin08/space_framework --remove-label "state:done" --add-label "state:released"
```

**Expected Output (record evidence):**
- Merge confirmation
- Release URL
- Story label updated to `state:released`

**Evidence (gh JSON):**
```bash
gh pr view 18 --repo nsin08/space_framework --json number,mergedAt,mergeCommit
```
```json
{
  "number": 18,
  "mergedAt": "2026-01-04T10:58:17Z",
  "mergeCommit": {
    "oid": "f6543abb08f12b0703b3f24c225fa71f464f9417"
  }
}
```
```bash
gh release view v0.2.0 --repo nsin08/space_framework --json name,url,tagName,createdAt
```
```json
{
  "name": "v0.2.0: Demo health endpoint",
  "url": "https://github.com/nsin08/space_framework/releases/tag/v0.2.0",
  "tagName": "v0.2.0",
  "createdAt": "2026-01-04T10:58:17Z"
}
```
```bash
gh issue view 17 --repo nsin08/space_framework --json number,labels
```
```json
{
  "number": 17,
  "labels": [
    { "name": "type:story" },
    { "name": "state:released" }
  ]
}
```

---

## Evidence Checklist

- [ ] Labels match state machine (Rule 01)
- [ ] Story links to Epic (Rule 04)
- [ ] PR links to Story (Rule 04)
- [ ] PR includes evidence mapping table
- [ ] Board shows items in correct columns
- [ ] Release references the PR

---

## Cleanup (Demo-Only)

If this was a one-off demo, use the cleanup script to close artifacts and remove the release/tag:

```bash
python scripts/demo_cleanup.py
```

---

**Related:** [Operating Manual](07-operating-manual.md) | [Project Boards](06-project-boards.md) | [Rule 12](../20-rules/12-label-taxonomy.md)
