# Guide: Framework Release + Versioning (Phase A)

**Purpose:** Define a pragmatic release/versioning approach for the framework  
**Audience:** Maintainers, Tech Leads, Downstream adopters  
**Last Updated:** 2026-01-04  

---

## Overview

Phase A keeps releases manual and lightweight. The goal is predictable upgrades for downstream repos.
This guide aligns with Rule 09 (versioning) but stays framework-specific and minimal.

---

## 1) Versioning Scheme (SemVer)

Use `MAJOR.MINOR.PATCH`:

- **MAJOR**: breaking changes to templates, rules, or workflow expectations
- **MINOR**: new guides, templates, or non-breaking enhancements
- **PATCH**: corrections, clarifications, or small fixes

Examples:
- `1.3.0` -> add new guide
- `1.3.1` -> fix typos or broken links
- `2.0.0` -> breaking changes to workflow rules

---

## 2) Changelog + Upgrade Notes

For Phase A, the **single source of truth is the GitHub Release notes**.

Each release note should include:

- **Changelog**: grouped by Added, Changed, Fixed
- **Upgrade Notes**: highlight any required action by downstream users

Minimal format:

```markdown
# v1.3.0 Release Notes

## Added
- New guide: End-to-End Demo

## Changed
- Updated label taxonomy guidance

## Fixed
- Corrected installation steps

## Upgrade Notes
- No breaking changes in this release.

**Full Changelog:** v1.2.0...v1.3.0
```

---

## 3) Downstream Pinning and Upgrade Guidance

Downstream repos should pin the framework intentionally:

### Option A: Git submodule (recommended for traceability)
- Pin to a tag: `vX.Y.Z`
- Upgrade by updating the submodule reference

### Option B: Git subtree
- Pin to a tag or commit
- Upgrade by pulling subtree changes

### Option C: Copy snapshot (lowest friction)
- Copy `50-templates/` + `70-enforcement/` + selected guides
- Track the source version in a `FRAMEWORK_VERSION` file

**Upgrade steps (all options):**
1. Compare release notes and upgrade notes
2. Update pinned version (tag/commit)
3. Re-run any install or validation steps
4. Confirm workflows and labels are still aligned

---

## 4) Minimal Release Checklist (Maintainers)

- [ ] Decide next version (SemVer)
- [ ] Update GitHub Release notes with changelog + upgrade notes
- [ ] Tag release: `vX.Y.Z`
- [ ] Create GitHub release with notes
- [ ] Confirm downstream guidance remains valid

---

## 5) How to Cut a Release (Manual)

```bash
# ensure main is clean and up to date
git switch main
git pull --ff-only

# create tag
git tag vX.Y.Z
git push origin vX.Y.Z

# create release with notes (GitHub Release is the source of truth)
gh release create vX.Y.Z --title "vX.Y.Z" --notes "## Added\n- ...\n\n## Changed\n- ...\n\n## Fixed\n- ...\n\n## Upgrade Notes\n- ..."
```

---

**Related:** [Rule 09](../20-rules/09-versioning.md) | [Project Initialization](04-project-initialization.md)
