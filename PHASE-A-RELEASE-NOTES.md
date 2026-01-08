# Phase A Release Notes — v1.0.0-alpha

**Release Date:** January 6, 2026  
**Status:** Ready for Adoption  
**Epic:** #2 (Phase A — Adoption + Consistency)

---

## What Is Phase A?

Phase A is the **lightweight governance foundation** of space_framework. It provides:

1. ✅ **Turnkey adoption** (< 10 min installation)
2. ✅ **Operational transparency** (GitHub Projects board recipe)
3. ✅ **Documentation integrity** (CI quality gates)
4. ✅ **Consistent labeling** (canonical label taxonomy)
5. ✅ **Day-to-day runbook** (PM operating manual)
6. ✅ **End-to-end validation** (reference demo)
7. ✅ **Versioning strategy** (SemVer + upgrade path)

**What it is NOT:** Phase A does not include hard enforcement (webhooks, immutable audit logging, cryptographic verification). Those are Phase B.

---

## How to Adopt Phase A

### Quick Start (< 10 minutes)

1. **Read the operating manual:**
   - [90-guides/07-operating-manual.md](90-guides/07-operating-manual.md)

2. **Run the installer:**
   - [90-guides/04-project-initialization.md](90-guides/04-project-initialization.md)
   - Installs templates, workflows, and PR template into `.github/`

3. **Set up your board:**
   - [90-guides/06-project-boards.md](90-guides/06-project-boards.md)
   - Create a GitHub Project with canonical label fields (< 15 min)

4. **Verify:**
   - Checklist in installation guide ensures workflows are active
   - Create a test issue using templates to confirm labels work

5. **Onboard your team:**
   - Share the operating manual and project board recipe
   - Start your first planning cycle using the cadence defined in the manual

---

## Key Deliverables

| Component | Location | Purpose |
|-----------|----------|---------|
| **Board Recipe** | [90-guides/06-project-boards.md](90-guides/06-project-boards.md) | GitHub Projects setup with field definitions and views |
| **Installation UX** | [90-guides/04-project-initialization.md](90-guides/04-project-initialization.md) | Step-by-step guide + PowerShell installer script |
| **Quality Gates** | [70-enforcement/](70-enforcement/) | Markdown lint + link check workflows (fail broken internal links) |
| **Label Taxonomy** | [20-rules/12-label-taxonomy.md](20-rules/12-label-taxonomy.md) | Canonical `type:*` and `state:*` definitions |
| **Operating Manual** | [90-guides/07-operating-manual.md](90-guides/07-operating-manual.md) | Daily cadence, board usage, work decomposition, evidence practices |
| **Demo** | [60-examples/08-end-to-end-demo.md](60-examples/08-end-to-end-demo.md) | Complete walkthrough with evidence screenshots |
| **Release Guide** | [90-guides/09-framework-release.md](90-guides/09-framework-release.md) | Versioning scheme, changelog format, upgrade paths |

---

## Stories Completed

| # | Title | State | Evidence |
|---|-------|-------|----------|
| #3 | GitHub Projects board recipe + operating model | ✅ Done | Board recipe guide + setup checklist |
| #4 | Installation UX (guide + scripts) for downstream repos | ✅ Done | Installation guide + PowerShell script + verification checklist |
| #5 | Framework quality gates (markdown lint + link check) | ✅ Done | Workflows in `70-enforcement/`, markdown-lint config, link checker setup |
| #6 | Canonical label taxonomy + alignment | ✅ Done | Label taxonomy doc, framework docs aligned to canonical labels |
| #8 | Demo reference validating end-to-end workflow | ✅ Done | Complete walkthrough with screenshots and evidence |
| #9 | Framework release + versioning process | ✅ Done | Release guide, SemVer scheme, downstream adoption models, release checklist |
| #10 | SDLC + Project Management operating manual | ✅ Done | Complete operational runbook with cadence, board mapping, evidence practices |

---

## Version & Compatibility

**Framework Version:** 1.0.0-alpha  
**Status:** Ready for downstream adoption  
**Stability:** Alpha (documentation-first; limited enforcement)

### Compatibility Notes

- **Projects v2 (GitHub):** Fully compatible. Board setup is tokenless.
- **GitHub Actions:** All workflows tested and active.
- **Node/PowerShell:** Installer supports both PowerShell (5.1+) and bash/zsh.

### Pinning Recommendations

#### For Submodule Users
```bash
git submodule add --branch main https://github.com/nsin08/space_framework.git framework/
cd framework
git checkout v1.0.0-alpha
cd ..
git add framework/
git commit -m "chore: pin space_framework to v1.0.0-alpha"
```

#### For Subtree Users
```bash
git subtree add --prefix framework https://github.com/nsin08/space_framework.git v1.0.0-alpha --squash
```

#### For Copy Users
```powershell
# PowerShell
.\scripts\install-framework.ps1 -version v1.0.0-alpha -target .github/
```

---

## Upgrade Path (Phase A → Phase B)

Phase B will introduce hard enforcement via:
- GitHub App webhooks for rule validation
- Immutable audit logging
- Cryptographic verification
- Enhanced compliance tooling

**Breaking changes expected.** Upgrade notes will be explicit at time of release. Current Phase A projects can coexist with Phase B adoption; upgrade is optional but recommended for new projects.

---

## Known Limitations (Phase A)

- **No API-driven board automation** (by design; Phase A keeps setup manual and reproducible)
- **External link checking is best-effort** (may have false positives on flaky URLs)
- **Label enforcement is via templates, not webhooks** (lightweight approach)
- **Audit logging is GitHub native** (no immutable external store)

---

## Support & Feedback

- **Issues:** File against [space_framework](https://github.com/nsin08/space_framework/issues)
- **Documentation:** All guides in [90-guides/](90-guides/)
- **Examples:** Reference implementations in [60-examples/](60-examples/)

---

## Next Steps

### For Teams Adopting Now
1. Adopt Phase A using the installation guide
2. Run the end-to-end demo to validate setup
3. Begin operating using the PM manual cadence

### For Framework Maintainers
1. Monitor Phase A adoption feedback
2. Plan Phase B scope (hard enforcement, audit logging)
3. Track feature requests and pain points from downstream projects

---

**Framework:** space_framework  
**Repository:** https://github.com/nsin08/space_framework  
**License:** Proprietary — All rights reserved.

---

**Release Completed By:** CodeOwner  
**Date:** 2026-01-06  
**Approval:** Epic #2 closed and tagged
