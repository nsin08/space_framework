# Rule 09: Versioning

**Purpose:** Semantic versioning for predictable releases.

**Enforcement:** GitHub Actions + Release automation

---

## Summary

All releases follow SemVer. Version bumps are automated based on commit types.

## Semantic Versioning

```
MAJOR.MINOR.PATCH
  │     │     │
  │     │     └──► Bug fixes (backward compatible)
  │     │
  │     └───────► New features (backward compatible)
  │
  └─────────────► Breaking changes
```

## Version Bump Rules

| Commit Type | Version Bump | Example |
|-------------|-------------|---------|
| `fix:` | PATCH | 1.2.3 → 1.2.4 |
| `feat:` | MINOR | 1.2.3 → 1.3.0 |
| `BREAKING CHANGE:` | MAJOR | 1.2.3 → 2.0.0 |
| `docs:` | None | N/A |
| `chore:` | None | N/A |
| `test:` | None | N/A |

## Commit Message Format

```
<type>(<scope>): <subject>

[body]

[BREAKING CHANGE: <description>]

Closes #<issue>
```

### Types

| Type | Description |
|------|-------------|
| `feat` | New feature |
| `fix` | Bug fix |
| `docs` | Documentation only |
| `style` | Formatting, no code change |
| `refactor` | Code change, no feature/fix |
| `perf` | Performance improvement |
| `test` | Adding tests |
| `chore` | Maintenance |

## Pre-release Versions

```
1.2.3-alpha.1    ← Early testing
1.2.3-beta.1     ← Feature complete, testing
1.2.3-rc.1       ← Release candidate
1.2.3            ← Production release
```

## Release Process

```
┌───────────┐     ┌────────────┐     ┌────────────┐     ┌────────────┐
│  Feature  │ ─►  │  Analyze   │ ─►  │  Bump      │ ─►  │  Publish   │
│  Merged   │     │  Commits   │     │  Version   │     │  Release   │
└───────────┘     └────────────┘     └────────────┘     └────────────┘
     │              │                   │                   │
     ▼              ▼                   ▼                   ▼
  CODEOWNER     Conventional       package.json        GitHub
  merges        commits parsed     updated             Release
```

## Release Notes Format

```markdown
# v1.3.0 Release Notes

## 🚀 New Features

- **JWT Authentication** (#42) - Add login endpoint with JWT tokens
- **Password Reset** (#55) - Add password reset via email

## 🐛 Bug Fixes

- **Null pointer fix** (#99) - Handle null password input

## 📝 Documentation

- Updated API reference (#88)

## ⚠️ Breaking Changes

- None

---

**Full Changelog:** v1.2.0...v1.3.0
```

## Automation

Release automation uses conventional commits:

```yaml
# .github/workflows/release.yml
name: Release

on:
  push:
    branches: [main]

jobs:
  release:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      
      - name: Analyze commits
        id: changelog
        uses: conventional-changelog/standard-version@v3
      
      - name: Create release
        uses: softprops/action-gh-release@v1
        with:
          tag_name: v${{ steps.changelog.outputs.version }}
          body: ${{ steps.changelog.outputs.changelog }}
```

---

**Rule ID:** 09-VERSIONING  
**Severity:** MANDATORY  
**Navigation:** [Rules Index](00-index.md) | [↑ Framework Home](../README.md)
