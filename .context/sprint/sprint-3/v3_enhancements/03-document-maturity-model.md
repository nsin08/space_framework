# 03: Document Maturity Model - DRAFT → PUBLISHED

**Purpose:** Clear progression from discussion → implementation → published reference  
**Why:** Keep discussions in .context/, publish to 60-examples/, avoid clutter in issues

---

## Maturity Stages

### Stage 1: DRAFT
**Location:** `.context/{topic}/`  
**Status:** Raw discussion, evolving  
**Audience:** Internal team discussion  
**Update Frequency:** Multiple times per day  
**Review Gate:** NONE (informal discussion)

**Examples:**
- `.context/v3_enhancements/01-decision-matrices.md`
- `.context/v3_enhancements/02-role-based-tags.md`
- `.context/role-qa-decision-matrix-draft.md`

**Characteristics:**
- Working notes, evolving content
- May contain multiple options or alternatives
- Informal tone acceptable
- Easy to change/delete
- Not discoverable via 60-examples/ index

**Who Can Edit:**
- Framework team, implementers, anyone
- Collaborative drafting allowed
- Minimal review needed

**When to Create:**
- Capturing discussion about feature/rule
- Exploring design options
- Working through scenarios

**When to Move to PROPOSED:**
- Decision made to implement
- Content stabilized
- Ready for implementation story

---

### Stage 2: PROPOSED
**Location:** PR to `60-examples/` or `20-rules/` directory  
**Status:** Ready for implementation, needs review  
**Audience:** Implementation team + CODEOWNER  
**Update Frequency:** As Story progresses  
**Review Gate:** QA + CODEOWNER approval required

**Examples:**
- PR with `60-examples/17-qa-decision-matrix.md` (in PR)
- PR with `60-examples/18-codeowner-decision-matrix.md` (in PR)
- PR with `20-rules/13-agent-confidence-autonomy.md` (in PR)

**Characteristics:**
- Content nearly final, but under review
- Incorporates feedback from implementation
- May be refined based on QA/CODEOWNER comments
- Not yet indexed (still in PR)
- Tied to specific Story (Story #23, #24, etc.)

**Who Can Review:**
- QA team (validates against real scenarios)
- CODEOWNER (checks compliance with existing rules)
- Other stakeholders as needed

**Review Criteria:**
- ✅ Based on real scenarios (not hypothetical)
- ✅ Consistent with existing framework rules
- ✅ Clear and actionable
- ✅ Examples included
- ✅ No contradictions with Rule 01, 06, 10, etc.

**When to Create:**
- Story created with clear AC
- Content ready for implementation
- No major design questions remaining

**When to Move to PUBLISHED:**
- PR approved by QA + CODEOWNER
- Merged to main branch
- Added to index
- Referenced in related rules/roles

---

### Stage 3: PUBLISHED
**Location:** `60-examples/`, `20-rules/`, `10-roles/`, `90-guides/` directory (in main branch)  
**Status:** Final, indexed, discoverable  
**Audience:** All framework users  
**Update Frequency:** Only bug fixes, rarely  
**Review Gate:** CODEOWNER approval + linked to Epic

**Examples:**
- `60-examples/17-qa-decision-matrix.md` (in main)
- `60-examples/00-index.md` (links to all examples)
- `20-rules/13-agent-confidence-autonomy.md` (in main)

**Characteristics:**
- Stable, production-ready
- Indexed and discoverable
- Actively used as reference
- Changes require new PR + review
- Considered "source of truth" for feature

**Who Can Reference:**
- All framework users
- Downstream projects
- Part of official documentation

**Who Can Edit:**
- Only CODEOWNER (via PR)
- Must have reason (bug fix, clarification, enhancement)

**When to Create:**
- Story merged and closed
- Content validated in real usage
- Ready for stable reference

**When to Move to DEPRECATED:**
- New version supersedes
- Feature no longer recommended
- Archive with deprecation notice

---

### Stage 4: DEPRECATED
**Location:** `history/` or original location (with deprecation notice)  
**Status:** Old version, archived  
**Audience:** Audit trail, historical reference  
**Update Frequency:** Never (read-only)  
**Review Gate:** None (historical record)

**Examples:**
- Old decision matrix format (superseded by new version)
- Legacy role definitions (replaced by new roles)
- Obsolete label taxonomy (before consolidation)

**Characteristics:**
- Still accessible for audit/history
- Marked as deprecated
- Points to newer version
- Not actively used

**When to Create:**
- Document superseded by new version
- Feature no longer recommended
- Need to preserve history

**Retention Policy:**
- Keep indefinitely for audit trail
- Mark clearly as deprecated
- Link to replacement

---

## File Organization by Maturity

### Draft Phase

```
.context/
├── v3_enhancements/               ← DRAFT DIRECTORY
│   ├── 00-index.md
│   ├── 01-decision-matrices.md
│   ├── 02-role-based-tags.md
│   ├── 03-document-maturity-model.md
│   └── 99-implementation-roadmap.md
├── role-qa-draft.md               ← INDIVIDUAL DRAFTS
├── role-codeowner-draft.md
└── some-other-exploration.md
```

**File Naming:** `{topic}-draft.md` or directory for related topics

---

### Proposed Phase (In Pull Request)

```
PR: "docs: implement QA decision matrix (Story #23)"

Files Modified:
├── 60-examples/17-qa-decision-matrix.md  (new)
├── 60-examples/00-index.md              (updated, link added)
└── 10-roles/06-reviewer.md              (updated, reference added)

PR Status: In Review by QA + CODEOWNER
```

---

### Published Phase (Main Branch)

```
60-examples/
├── 00-index.md
│   ├── Links to: 17-qa-decision-matrix.md
│   ├── Links to: 18-codeowner-decision-matrix.md
│   └── Links to: 19-role-based-labels-guide.md
├── 17-qa-decision-matrix.md              ✅ PUBLISHED
├── 18-codeowner-decision-matrix.md       ✅ PUBLISHED
└── 19-role-based-labels-guide.md         ✅ PUBLISHED

20-rules/
├── 13-agent-confidence-autonomy.md       ✅ PUBLISHED

10-roles/
├── 06-reviewer.md (updated with references)

90-guides/
├── 09-document-maturity-model.md         ✅ PUBLISHED
```

---

## Progression Workflow

```
Step 1: DRAFT Creation
.context/v3_enhancements/01-decision-matrices.md
                     ↓ (Discussion complete, need to implement)

Step 2: Story Created
Create Story #23: "Implement QA decision matrix"
                     ↓ (Assign to implementer)

Step 3: Implementation (Implementer Working)
Implementer reads .context/01-decision-matrices.md
Implementer creates PR with 60-examples/17-qa-decision-matrix.md
                     ↓ (PR in state:in-review)

Step 4: PROPOSED (QA Review)
QA validates against real scenarios (PR #15, #19)
QA checks consistency with existing rules
QA posts review comments
                     ↓ (QA approves)

Step 5: PROPOSED (CODEOWNER Review)
CODEOWNER checks compliance with framework
CODEOWNER verifies no contradictions
CODEOWNER approves for merge
                     ↓ (Both approved, ready to merge)

Step 6: Merge to Main
PR merged: 60-examples/17-qa-decision-matrix.md → main branch
           60-examples/00-index.md updated with link
           20-rules/13-... updated with reference
                     ↓ (Merged)

Step 7: Index & Reference
Update 60-examples/00-index.md
  Add link to 17-qa-decision-matrix.md
Update 20-rules/13-agent-confidence-autonomy.md
  Add "See 60-examples/17 for QA decision implementation"
                     ↓ (Indexed, discoverable)

Step 8: PUBLISHED & Stable
Document accessible via:
  • 60-examples/00-index.md (link)
  • GitHub search (finds 17-qa-decision-matrix.md)
  • 20-rules/13 reference (internal link)
                     ↓ (Ready for use)

Step 9: Final State (PUBLISHED)
Users reference: "See 60-examples/17 for QA decision logic"
Framework stable, low-change rate
Changes only for bug fixes, via new PR
                     ↓ (Permanent reference)
```

---

## Linking Strategy

### ❌ DON'T: Embed Large Documents in Issues

```markdown
Issue: "Create QA decision matrix"

Body:
## QA Decision Matrix

[entire 500-line decision tree here]
[huge table]
[all examples]

❌ PROBLEM: Issue becomes unreadable, not searchable
```

### ✅ DO: Link to Examples

```markdown
Issue: "Create QA decision matrix"

Body:
**Reference:** See .context/v3_enhancements/01-decision-matrices.md

Implementation will produce: 60-examples/17-qa-decision-matrix.md

## Acceptance Criteria
- [ ] QA decision tree documented in 60-examples/17
- [ ] Real examples from PR #15, #19 included
- [ ] Linked in 60-examples/00-index.md

✅ SOLUTION: Issue clean, reference clear
```

### ✅ DO: Link in Epic Description

```markdown
# Epic: Role-Based Decision Frameworks

## Discussion
See .context/v3_enhancements/ directory for development notes.

## Stories

- [ ] Story 23: Implement QA decision matrix
  Output: 60-examples/17-qa-decision-matrix.md
  
- [ ] Story 24: Implement CODEOWNER decision matrix
  Output: 60-examples/18-codeowner-decision-matrix.md

## Related Documentation

- [20-rules/13-agent-confidence-autonomy.md](../20-rules/13-agent-confidence-autonomy.md)
- [60-examples/17-qa-decision-matrix.md](../60-examples/17-qa-decision-matrix.md)
```

### ✅ DO: Keep Discussions in .context/

```markdown
PR #23 Review Comment:

"Design decision question: Should QA block or approve when CI pending?

See .context/v3_enhancements/01-decision-matrices.md for discussion.

Current approach: APPROVE WITH CAVEAT (non-blocking)"

✅ SOLUTION: Keeps PR clean, references discussion location
```

---

## Indexing Strategy

### Master Index: `60-examples/00-index.md`

```markdown
# 60: Examples & Reference Implementations

## Decision Frameworks

- [17-qa-decision-matrix.md](17-qa-decision-matrix.md)
  Purpose: QA approval/blocking decisions with confidence heuristics
  From: Story #23, Epic [TBD]
  Related Rule: 20-rules/13-agent-confidence-autonomy.md

- [18-codeowner-decision-matrix.md](18-codeowner-decision-matrix.md)
  Purpose: CODEOWNER merge decisions with autonomous actions
  From: Story #24, Epic [TBD]
  Related Rule: 20-rules/13-agent-confidence-autonomy.md

- [19-role-based-labels-guide.md](19-role-based-labels-guide.md)
  Purpose: GitHub label taxonomy for role responsibility tracking
  From: Story #25, Epic [TBD]
  Related Rule: 20-rules/12-label-taxonomy.md

## Document Maturity Reference

- [90-guides/09-document-maturity-model.md](../90-guides/09-document-maturity-model.md)
  How-to guide for document lifecycle (DRAFT → PUBLISHED)
  From: Story #26, Epic [TBD]
```

---

## Validation Checklist

**Before Moving from DRAFT to PROPOSED:**
- [ ] All major design questions answered
- [ ] Based on real scenarios (not hypothetical)
- [ ] Consistent with existing rules (Rule 01, 06, 10, etc.)
- [ ] Examples included
- [ ] Story created with clear AC

**Before Moving from PROPOSED to PUBLISHED:**
- [ ] PR approved by QA
- [ ] PR approved by CODEOWNER
- [ ] PR merged to main
- [ ] Index updated with link
- [ ] Related rules updated with references

**Before Moving from PUBLISHED to DEPRECATED:**
- [ ] New version ready and published
- [ ] Deprecation notice added to old version
- [ ] Link to new version added
- [ ] Users notified of change

---

## FAQ

**Q: Why use .context/ for drafts instead of publishing PRs directly?**
A: Drafts in .context/ allow rapid iteration without PR overhead. Once stable, create PR to publish. Reduces review friction for early-stage exploration.

**Q: Can we delete draft files?**
A: Yes. Once published, delete DRAFT files. Reduce clutter. Keep only if active discussion.

**Q: How long should a document stay in PROPOSED?**
A: Typically 1-2 days of QA/CODEOWNER review. If longer, check for blockers.

**Q: Can users directly edit published documents?**
A: No. Published documents are stable. Changes require PR + review. Exceptions for obvious typos/fixes (fast-track approval).

**Q: What if we find an issue in a published document?**
A: Open new PR with fix. Include link to original document + issue that triggered fix.

**Q: How do we handle multiple versions?**
A: Keep only latest version published. Archive old versions in `history/` with deprecation notice.

