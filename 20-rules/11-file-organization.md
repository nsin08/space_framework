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
- ƒ?O Tests in project root
- ƒ?O Tests scattered in source directories (except when language convention requires co-location)

**Example:**
```
ƒo. tests/unit/test_state_machine.py
ƒo. tests/integration/test_workflow.py
ƒ?O test_validation.py (root)
ƒ?O src/test_helper.py (source dir)
```

### 2. Context Taxonomy (.context/)

| Category | Location | Committed? | What goes here |
|----------|----------|------------|----------------|
| **Temp (default for agent-created)** | `.context/temp/` | ƒ?O No (git-ignored) | Scratch work, one-offs, drafts, local logs |
| **Issue workspaces** | `.context/issues/{repo}-{issue}-{slug}__gh/` | ƒ?O No (git-ignored) | PR bodies, issue snapshots, per-issue notes/drafts |
| **Sprint** | `.context/sprint/` | ƒo. Yes | Sprint plans, retros, sprint notes |
| **Project** | `.context/project/` | ƒo. Yes | Architecture, ADRs, meeting notes, runbooks |
| **Reports** | `.context/reports/` | ƒ?O No (git-ignored) | Generated outputs (coverage, scans, metrics) |

**Default rule:** Any file created by an agent starts in `.context/temp/` unless it is clearly an **issue**, **sprint**, or **project** artifact.

**Legacy:** `.context/tasks-*` is deprecated (use `.context/issues/...`). Keep it only for backward compatibility.

**Examples:**
```
ƒo. .context/temp/debug_token.py
ƒo. .context/issues/space-123-add-auth__gh/pr-body.md
ƒo. .context/issues/space-123-add-auth__gh/analysis.json
ƒo. .context/sprint/sprint-3/sprint_3_plan.md
ƒo. .context/project/adr/0001-auth-tokens.md
ƒo. .context/reports/test-coverage-2024.html
ƒ?O .context/notes.md (unclassified; move to temp/project/sprint/issues)
```

### 3. Temporary & Debug Scripts

| Type | Required Location | Lifetime | Purpose |
|------|------------------|----------|---------|
| Debug scripts | `.context/temp/` or `.context/issues/{...}__gh/` | Delete after Story done | Issue-specific debugging |
| Check scripts | `.context/temp/` or `.context/issues/{...}__gh/` | Delete after Story done | One-off validation |
| Test utilities | `.context/temp/` or `.context/issues/{...}__gh/` | Delete after Story done | Temporary helpers |

**Blocked Patterns:**
- ƒ?O `debug_*.py`, `check_*.py`, `temp_*.py` in project root
- ƒ?O `scratch_*.sh`, `test_something.sh` in project root

**Examples:**
```
ƒo. .context/temp/check_permissions.sh
ƒo. .context/issues/space-123-add-auth__gh/debug_token.py
ƒ?O check_keywords.py (root)
ƒ?O debug_validation.py (root)
ƒ?O temp_test.py (root)
```

### 4. Issue Workspace Structure

When working on a specific issue/Story, create a dedicated **issue workspace**:

```
.context/issues/{repo-key}-{issue-number}-{slug}__gh/
ƒ"oƒ"?ƒ"? issue_{id}.md          # DO NOT EDIT (GitHub snapshot)
ƒ"oƒ"?ƒ"? issue_{id}.json        # Raw API response (optional)
ƒ"oƒ"?ƒ"? plan_{id}.json         # Implementation plan (agent updates)
ƒ"oƒ"?ƒ"? journal_{id}.ndjson    # Verification log (command + exit code)
ƒ"oƒ"?ƒ"? notes_{id}.md          # Working notes
ƒ""ƒ"?ƒ"? *.py, *.sh, *.js       # Temp scripts (delete after Story done)
```

**Naming Convention:**
- `{repo-key}` = Repository identifier (e.g., `space-framework`)
- `{issue-number}` = GitHub issue number (e.g., `123`)
- `{slug}` = Short description in kebab-case (e.g., `add-authentication`)
- Suffix `__gh` = Indicates GitHub-tracked issue

**Example:**
```
.context/issues/space-framework-42-fix-state-machine__gh/
ƒ"oƒ"?ƒ"? issue_space-framework-42.md
ƒ"oƒ"?ƒ"? plan_space-framework-42.json
ƒ"oƒ"?ƒ"? journal_space-framework-42.ndjson
ƒ""ƒ"?ƒ"? debug_transitions.py
```

## Transition Rules (State-Aware)

### When Moving Story to `state:in-review` (Opening PR)

**Required:**
- ƒo. All tests in `tests/` directory
- ƒo. No temp files in project root
- ƒo. Context documents classified into `.context/project/` or `.context/sprint/`
- ƒo. Issue workspace exists if issue-specific artifacts were used

**Blocked:**
- ƒ?O `debug_*.py`, `check_*.py`, `temp_*.py` in root
- ƒ?O Tests outside `tests/`
- ƒ?O Reports/specs in root

**Enforcement:** GitHub Actions (70-enforcement/17-file-organization.yml) validates on PR open.

### When Moving Story to `state:done` (Merging PR)

**Required:**
- ƒo. Temp artifacts cleaned up OR
- ƒo. Relevant notes promoted to `.context/project/` or `.context/sprint/`

**Exception:** An issue workspace can remain if the Story spawns follow-up work.

## .gitignore Requirements

The following MUST be in `.gitignore`:

```gitignore
# Context: Local-only temp, issue workspaces, and reports
.context/temp/
.context/issues/
.context/tasks-*/   # legacy (deprecated)
.context/reports/
```

This ensures:
- Temp/issue workspaces are local-only (not shared via Git)
- Generated reports are not committed
- Scratch artifacts are not accidentally committed

## Verification

**Pre-PR Manual Check:**
```bash
# List files that violate rules (run from repo root)
git ls-files | grep -E '^(test_|.*_test\\.py|debug_|check_|temp_)' | grep -v '^tests/'
git ls-files | grep -E '^[^/]+_(REPORT|SPEC|DESIGN|ARCHITECTURE|DECISION)\\.md$'
```

**GitHub Actions Check (Automated):**
- Scans PR file changes
- Rejects if temp files in wrong location
- Rejects if tests not in `tests/`
- Warns if unclassified context docs are in root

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
- Default-safe location for drafts (`.context/temp/`)
- Predictable classification (issue/sprint/project)

**For Human Reviewers:**
- Clean PRs without temp file pollution
- Predictable file locations
- Clear separation: durable docs vs scratch

**For Projects:**
- Clean repository structure
- Easy cleanup of temp artifacts
- Consistent across all issues/stories

---

**Navigation:** [ƒ+` Rules Index](00-index.md) | [ƒ+? Rule 10](10-ai-agent-boundaries.md)
