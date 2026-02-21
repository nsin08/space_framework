# Rule 07: Branch Naming

**Purpose:** Consistent branch names for traceability and automation.

**Enforcement:** Pre-commit hooks + GitHub Actions

---

## Summary

Branch names MUST follow the pattern. Non-conforming branches are REJECTED.

## The Pattern (REQUIRED)

```
<type>/<issue-id>-<slug>
```

### Components

| Component | Required | Description | Example |
|-----------|----------|-------------|---------|
| `type` | Yes | Work category | `feature`, `fix`, `docs` |
| `issue-id` | Yes | GitHub issue number | `42`, `108` |
| `slug` | Yes | Short description | `jwt-login`, `null-fix` |

## Allowed Types

| Type | Usage | Example |
|------|-------|---------|
| `feature/` | New functionality | `feature/42-jwt-login` |
| `fix/` | Bug fixes | `fix/99-null-pointer` |
| `docs/` | Documentation | `docs/55-api-readme` |
| `chore/` | Maintenance, deps | `chore/60-update-deps` |
| `refactor/` | Code restructure | `refactor/70-auth-module` |
| `test/` | Test additions | `test/80-coverage` |
| `perf/` | Performance | `perf/90-query-optimize` |
| `hotfix/` | Emergency fix (production) | `hotfix/123-critical-crash` |

## Examples

### ✅ Valid Names

```
feature/42-jwt-login-endpoint
fix/99-null-pointer-exception
docs/55-api-documentation
chore/60-update-dependencies
refactor/70-extract-auth-service
test/80-increase-coverage
perf/90-optimize-database-query
hotfix/123-critical-crash
```

### ❌ Invalid Names

```
jwt-login                    # Missing type and issue ID
feature/jwt-login            # Missing issue ID
42-jwt-login                 # Missing type
feature-42-jwt-login         # Wrong separator (dash vs slash)
Feature/42-jwt-login         # Type must be lowercase
feature/42                   # Missing slug
```

## Branching Strategy (Recommended)

This framework assumes a GitFlow-lite model:

- `feature/*` branches from `develop` → merge to `develop` via PR
- `release/*` branches from `develop` → stabilize → merge to `main` via PR
- `hotfix/*` branches from `main` → merge to `main` via PR → back-merge to `develop` via PR

### Branch Naming Exceptions

- The strict `<type>/<issue-id>-<slug>` pattern applies to work branches: `feature|fix|docs|chore|refactor|test|perf|hotfix`
- `release/*` branches are versioned (not issue-scoped). Recommended patterns:
  - `release/v1.2.3`
  - `release/2026-01-22`

## Protected Branches

These branches have special rules:

| Branch | Purpose | Direct Push |
|--------|---------|-------------|
| `main` | Production | ❌ Blocked |
| `develop` | Integration | ❌ Blocked |
| `release/*` | Release prep | ❌ Blocked |
| `hotfix/*` | Emergency fix | ƒ?O Blocked (break-glass only) |

## Automation Linkage

Branch name automatically links to Story:

```
feature/42-jwt-login
         │
         ▼
     Links to Issue #42
         │
         ▼
     PR auto-populates "Closes #42"
```

## Enforcement

### Pre-commit Hook

```bash
#!/bin/bash
# .git/hooks/pre-commit or via husky

BRANCH=$(git symbolic-ref --short HEAD)
PATTERN="^(feature|fix|docs|chore|refactor|test|perf)/[0-9]+-[a-z0-9-]+$"

if [[ ! $BRANCH =~ $PATTERN ]]; then
  echo "❌ Branch name '$BRANCH' does not match required pattern"
  echo "✅ Use: <type>/<issue-id>-<slug>"
  echo "   Example: feature/42-jwt-login"
  exit 1
fi
```

### GitHub Action

See: `70-enforcement/06-pr-validation.yml`

```yaml
steps:
  - name: Validate branch name
    run: |
      BRANCH="${{ github.head_ref }}"
      if [[ ! $BRANCH =~ ^(feature|fix|docs|chore|refactor|test|perf|hotfix)/[0-9]+-[a-z0-9-]+$ ]]; then
        echo "::error::Invalid branch name: $BRANCH"
        exit 1
      fi
```

---

**Rule ID:** 07-BRANCH-NAMING  
**Severity:** MANDATORY  
**Navigation:** [Rules Index](00-index.md) | [↑ Framework Home](../README.md)
