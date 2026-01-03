# Example: Release Notes

**Purpose:** Shows auto-generated release notes format.

---

## Release v1.2.0

```markdown
# v1.2.0 Release Notes

**Release Date:** 2024-01-20
**Release Manager:** @devops-lead

---

## 🚀 New Features

### User Authentication System

- **User Registration** ([#110](../../pull/110)) - Closes [#102](../../issues/102)
  - POST /api/auth/register endpoint
  - Email/password validation
  - Bcrypt password hashing

- **User Login** ([#111](../../pull/111)) - Closes [#103](../../issues/103)
  - POST /api/auth/login endpoint
  - JWT token generation
  - 24-hour token expiry

- **Auth Middleware** ([#112](../../pull/112)) - Closes [#104](../../issues/104)
  - Token validation middleware
  - Protected route support
  - Role-based access control

---

## 🐛 Bug Fixes

- **Fix null pointer in user lookup** ([#113](../../pull/113)) - Closes [#99](../../issues/99)
  - Handle missing user gracefully
  - Return proper 404 instead of 500

---

## 📝 Documentation

- Updated API reference with auth endpoints
- Added authentication guide to README
- Added Postman collection for auth testing

---

## ⚠️ Breaking Changes

None in this release.

---

## 📦 Dependencies

| Package | Change | From | To |
|---------|--------|------|----|
| jsonwebtoken | Added | - | 9.0.0 |
| bcrypt | Added | - | 5.1.0 |
| express | Updated | 4.18.0 | 4.18.2 |

---

## 🧪 Testing

| Metric | Value |
|--------|-------|
| Total Tests | 163 |
| New Tests | 23 |
| Coverage | 87% |
| Pass Rate | 100% |

---

## 📊 Traceability

| Epic | Stories | PRs | Status |
|------|---------|-----|--------|
| #101 Auth System | #102, #103, #104 | #110, #111, #112 | ✅ Released |
| #95 Bug Fixes | #99 | #113 | ✅ Released |

---

## 🚀 Deployment

- **Deployed to:** Production
- **Deployment time:** 2024-01-20 14:30 UTC
- **Rollback plan:** Revert to v1.1.5 tag
- **Verification:** Health check passed, smoke tests passed

---

## 👥 Contributors

- @alice-dev - Registration endpoint
- @bob-dev - Login endpoint
- @charlie-dev - Auth middleware
- @sarah-reviewer - Code review
- @codeowner - Merge and release

---

**Full Changelog:** [v1.1.5...v1.2.0](../../compare/v1.1.5...v1.2.0)
```

---

## Automated Generation

Release notes are auto-generated from:

1. **PR titles and bodies** - Parsed for linked issues
2. **Commit messages** - Conventional commits parsed
3. **Issue labels** - Categorization (feature, fix, docs)
4. **CHANGELOG.md** - Manual additions merged in

### GitHub Action Snippet

```yaml
- name: Generate Release Notes
  uses: actions/github-script@v7
  with:
    script: |
      const { data: pulls } = await github.rest.pulls.list({
        owner: context.repo.owner,
        repo: context.repo.repo,
        state: 'closed',
        base: 'main',
        sort: 'updated',
        direction: 'desc',
        per_page: 100
      });
      
      const sinceLastRelease = pulls.filter(pr => 
        pr.merged_at > lastReleaseDate
      );
      
      const features = [];
      const fixes = [];
      const docs = [];
      
      for (const pr of sinceLastRelease) {
        const linkedIssue = pr.body?.match(/[Cc]loses #(\d+)/);
        const entry = `- **${pr.title}** ([#${pr.number}](${pr.html_url}))`;
        
        if (pr.labels.some(l => l.name === 'type:feature')) {
          features.push(entry);
        } else if (pr.labels.some(l => l.name === 'type:fix')) {
          fixes.push(entry);
        } else if (pr.labels.some(l => l.name === 'type:docs')) {
          docs.push(entry);
        }
      }
      
      // Generate markdown...
```

---

**Navigation:** [Examples Index](00-index.md) | [↑ Framework Home](../README.md)
