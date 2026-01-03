# Quick Start: I'm an Architect

**Role:** Architect / Tech Lead

---

## Your Mission

You validate feasibility and design solutions. You break Epics into implementable Stories.

## Quick Actions

### Validate Idea Feasibility

1. Review approved Idea
2. Assess technical feasibility
3. Identify major risks
4. Estimate high-level effort
5. Recommend approve or needs-revision

### Create Epic from Idea

1. Use **🎯 Epic** template
2. Link: `Parent: #<idea-id>`
3. Document architecture approach
4. List components affected
5. Identify dependencies
6. Define clear non-goals

### Break Epic into Stories

1. Identify logical work units
2. Each Story = 1-3 days work max
3. Stories should be independently testable
4. Define clear acceptance criteria
5. Sequence stories (what depends on what)

### Architecture Decision Records

For significant decisions:

```markdown
## ADR: [Decision Title]

**Status:** Proposed/Accepted/Deprecated
**Date:** YYYY-MM-DD

### Context
[What is the issue?]

### Decision
[What did we decide?]

### Consequences
[What happens because of this decision?]
```

## Story Sizing Guide

| Size | Criteria | Example |
|------|----------|--------|
| Small (1-2 pts) | Single file, clear path | Add validation |
| Medium (3-5 pts) | Multiple files, some design | New endpoint |
| Large (8+ pts) | **Split it!** | Too big |

## Your Checkpoints

| When | Your Action |
|------|-------------|
| Idea approved | Validate feasibility |
| Creating Epic | Document architecture |
| Breaking Stories | Ensure each is atomic |
| Technical questions | Provide guidance |
| Security concerns | Involve PenTester |

---

**Navigation:** [Quick Start Index](00-index.md) | [↑ Framework Home](../README.md)
