# Rule 11: File Organization & Context Hygiene

**Purpose:** Enforce file placement, temp file management, and context structure.

**Enforcement:** GitHub Actions (70-enforcement/17-file-organization.yml)

---

## Summary

All files must be placed in designated directories. Temp files, context documents, tests, and source code follow strict organization rules to prevent repository pollution.

## File Placement Rules

### 1. Test Files

| Pattern | Required Location | Rationale |
|---------|------------------|-----------|
| `test_*.py`, `*_test.py` | `tests/unit/` or `tests/integration/` | Consistent test discovery |
| `*_spec.ts`, `*.test.ts` | `tests/` | Language convention |
| `*_test.go`, `*_spec.rb` | `tests/` | Language convention |

**Blocked Patterns:**
- ❌ Tests in project root
- ❌ Tests scattered in source directories (except when language convention requires co-location)

**Example:**
```
✅ tests/unit/test_state_machine.py
✅ tests/integration/test_workflow.py
❌ test_validation.py (root)
❌ src/test_helper.py (source dir)
```

### 2. Agent Workspace (.context/)

| Type | Location | Committed? | Purpose |
|------|----------|------------|---------|
| Agent temp files | `.context/tasks-{repo}-{issue}-{slug}__gh/` | ❌ No (git-ignored) | AI agent working directory |
| Task artifacts | `.context/tasks-{repo}-{issue}-{slug}__gh/*` | ❌ No (git-ignored) | Plans, analyses, scratch work |
| Reports | `.context/reports/` | ❌ No (git-ignored) | Generated analysis/metrics |

**Purpose:** Agents create isolated task workspaces to avoid cluttering the repo. All `.context/tasks-*` and `.context/reports/` are git-ignored.

**Examples:**
```
✅ .context/tasks-space-123-add-auth__gh/plan.md
✅ .context/tasks-space-123-add-auth__gh/analysis.json
✅ .context/reports/test-coverage-2024.html
❌ .context/handoff.md (not a standard requirement)
❌ .context/project.md (not a standard requirement)
❌ .context/decisions/ (not a standard location - can be added per project)
```

### 3. Temporary & Debug Scripts

| Type | Required Location | Lifetime | Purpose |
|------|------------------|----------|---------|
| Debug scripts | `.context/tasks-{id}-{slug}__gh/` | Delete after Story done | Issue-specific debugging |
| Check scripts | `.context/tasks-{id}-{slug}__gh/` | Delete after Story done | One-off validation |
| Test utilities | `.context/tasks-{id}-{slug}__gh/` | Delete after Story done | Temporary helpers |

**Blocked Patterns:**
- ❌ `debug_*.py`, `check_*.py`, `temp_*.py` in project root
- ❌ `scratch_*.sh`, `test_something.sh` in project root

**Examples:**
```
✅ .context/tasks-space-123-add-auth__gh/debug_token.py
✅ .context/tasks-space-123-add-auth__gh/check_permissions.sh
❌ check_keywords.py (root)
❌ debug_validation.py (root)
❌ temp_test.py (root)
```

### 4. Task Workspace Structure

When working on a Story, create a dedicated workspace:

```
.context/tasks-{repo-key}-{issue-number}-{slug}__gh/
├── issue_{id}.md          # DO NOT EDIT (GitHub snapshot)
├── issue_{id}.json        # Raw API response (optional)
├── plan_{id}.json         # Implementation plan (agent updates)
├── journal_{id}.ndjson    # Verification log (command + exit code)
├── notes_{id}.md          # Working notes
└── *.py, *.sh, *.js       # Temp scripts (delete after Story done)
```

**Naming Convention:**
- `{repo-key}` = Repository identifier (e.g., `space-framework`)
- `{issue-number}` = GitHub issue number (e.g., `123`)
- `{slug}` = Short description in kebab-case (e.g., `add-authentication`)
- Suffix `__gh` = Indicates GitHub-tracked issue

**Example:**
```
.context/tasks-space-framework-42-fix-state-machine__gh/
├── issue_space-framework-42.md
├── plan_space-framework-42.json
├── journal_space-framework-42.ndjson
└── debug_transitions.py
```

## Transition Rules (State-Aware)

### When Moving Story to `state:in-review` (Opening PR)

**Required:**
- ✅ All tests in `tests/` directory
- ✅ No temp files in project root
- ✅ Context documents in `.context/`
- ✅ Task workspace exists if temp scripts were used

**Blocked:**
- ❌ `debug_*.py`, `check_*.py`, `temp_*.py` in root
- ❌ Tests outside `tests/`
- ❌ Reports/specs in root

**Enforcement:** GitHub Actions (70-enforcement/17-file-organization.yml) validates on PR open.

### When Moving Story to `state:done` (Merging PR)

**Required:**
- ✅ Task workspace cleaned up OR
- ✅ Relevant notes archived to `.context/project.md` or `.context/decisions/`

**Exception:** Task workspace can remain if Story spawns follow-up work.

## .gitignore Requirements

The following MUST be in `.gitignore`:

```gitignore
# Context: Local-only task workspaces and reports
.context/tasks-*/
.context/reports/
```

This ensures:
- Task workspaces are local-only (not shared via Git)
- Generated reports are not committed
- Temp scripts are not accidentally committed

## Verification

**Pre-PR Manual Check:**
```bash
# List files that violate rules (run from repo root)
git ls-files | grep -E '^(test_|.*_test\.py|debug_|check_|temp_)' | grep -v '^tests/'
git ls-files | grep -E '^[^/]+_(REPORT|SPEC|DESIGN|ARCHITECTURE)\.md$'
```

**GitHub Actions Check (Automated):**
- Scans PR file changes
- Rejects if temp files in wrong location
- Rejects if tests not in `tests/`
- Warns if context docs in root (can override with justification)

## Exceptions

### Exception 1: README.md in Root
- `README.md` stays in project root (standard convention)
- Other markdown files should be in `.context/` unless they're top-level guides

### Exception 2: Language-Specific Test Co-location
- If language convention requires tests alongside source (e.g., Go `*_test.go`), that's permitted
- Document in project `README.md` if using non-standard test layout

### Exception 3: Framework Meta-Files
- Files that ARE the framework (not using the framework) can have different rules
- Example: space_framework's own documentation structure

## Benefits

**For AI Agents:**
- Clear rules on WHERE to write files
- No guessing about temp file placement
- Consistent context structure across projects

**For Human Reviewers:**
- Clean PRs without temp file pollution
- Predictable file locations
- Easy to find context and debug scripts

**For Projects:**
- Clean repository structure
- Easy to clean up task artifacts
- Consistent across all issues/stories

---

**Navigation:** [↑ Rules Index](00-index.md) | [← Rule 10](10-ai-agent-boundaries.md)
