# space_framework

**SDLC Governance Control Plane — AI-Native Framework**

> Enforcement-first workflow governance for AI-assisted software delivery.

---

## What This Is

This framework provides **system-enforced** SDLC governance that works with AI agents. It is NOT a documentation template—it's a control plane where:

- Rules are **enforced**, not suggested
- AI agents follow **same rules** as humans
- Every transition is **auditable**
- Compliance is **built-in**, not bolted-on

## Quick Start

### Initialize Project with Framework

**Prompt to use at project start:** AI agents should use the V2 prompt in [COPILOT-INSTRUCTIONS-TEMPLATE-V2.md](COPILOT-INSTRUCTIONS-TEMPLATE-V2.md) when initializing a new project.

### Ongoing Usage

**For AI Agents:** Load `10-roles/00-shared-context.md` first, then your role file.

**For Humans:** Start at `00-quick-start/00-index.md` and find your role.

## Directory Structure

```
space_framework/
├── 00-quick-start/     # Human-friendly role guides
├── 10-roles/           # AI agent prompts (structured)
├── 20-rules/           # ENFORCED governance rules
├── 50-templates/       # Issue and PR templates
├── 60-examples/        # Real-world examples
├── 70-enforcement/     # GitHub Actions workflows
└── 90-guides/          # Integration and adoption
```

## Numbering Convention

| Range | Purpose |
|-------|--------|
| 00-09 | Quick start / Entry points |
| 10-19 | Roles (AI agent prompts) |
| 20-29 | Rules (ENFORCED) |
| 30-39 | Compliance (reserved) |
| 40-49 | Runbooks (reserved) |
| 50-59 | Templates |
| 60-69 | Examples |
| 70-79 | Enforcement (GitHub Actions) |
| 90-99 | Guides / Reference |

## Core Principle

```
┌─────────────────────────────────────────────────────────────────┐
│  AI agents are TOOLS, not AUTHORITIES                           │
│                                                                 │
│  • AI can SUGGEST code          → Human must REVIEW            │
│  • AI can DRAFT PRs             → Human must SUBMIT            │
│  • AI can ANALYZE issues        → Human must DECIDE            │
│                                                                 │
│  ✗ AI CANNOT merge    ✗ AI CANNOT approve    ✗ AI CANNOT skip  │
└─────────────────────────────────────────────────────────────────┘
```

## Usage Pattern

### For AI Agents
```markdown
[Role: Implementer]

Load context:
- 10-roles/00-shared-context.md
- 10-roles/05-implementer.md
- 20-rules/03-definition-of-done.md

Task: Implement Story #45
```

### For Humans
```
1. Go to 00-quick-start/
2. Find your role guide
3. Follow step-by-step instructions
```

## State Machine (The Core Rule)

```
Idea → Approved → Ready → In Progress → In Review → Done → Released
```

**Every transition is enforced.** See `20-rules/01-state-machine.md`.

---

## Phase A: Ready for Adoption

**Phase A v1.0.0-alpha** is complete and ready for downstream adoption.

- **Lightweight governance:** Installation < 10 min
- **Operational transparency:** GitHub Projects board recipe
- **Quality gates:** CI workflows prevent documentation drift
- **Day-to-day runbook:** PM operating manual

See [PHASE-A-RELEASE-NOTES.md](PHASE-A-RELEASE-NOTES.md) for adoption instructions and [CHANGELOG.md](CHANGELOG.md) for full details.

**Next:** Phase B (auditor-grade control plane with hard enforcement) — In Planning.

---

**Version:** 1.0.0-alpha (Phase A)  
**Status:** Production Ready — Phase A Complete  
**Proprietary:** All rights reserved.
