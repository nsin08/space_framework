# Quick Start: I'm a Project Manager

**Role:** Project Manager / Team Lead

---

## Your Mission

You ensure work flows smoothly. You assign work, remove blockers, and track progress.

## Quick Actions

### Assign Work to Implementers

1. Find Stories with `state:ready`
2. Verify Definition of Ready satisfied
3. Assign to appropriate IC
4. Update label to `state:in-progress`

### Track Progress

1. Monitor `state:in-progress` items
2. Check for blockers (label `state:blocked`)
3. Ensure PRs are moving through review

### Remove Blockers

1. Identify `state:blocked` items
2. Determine blocking reason
3. Engage appropriate role to unblock
4. Document resolution

### Facilitate Sprint/Cycle

1. Plan: Pull from `state:ready` backlog
2. Daily: Check blockers and progress
3. Review: Validate completed work
4. Retro: Capture improvements

## State Transitions You Control

| From | To | When |
|------|----|------|
| `ready` | `in-progress` | You assign IC |
| Any | `blocked` | Blocker identified |
| Any | `on-hold` | Work paused |

## Your Checkpoints

| When | Your Action |
|------|-------------|
| Story ready | Assign to IC |
| PR opened | Ensure reviewer assigned |
| Review stalled | Nudge reviewer |
| Blocked | Escalate/resolve |
| Merged | Verify Story closed |

## Metrics to Track

| Metric | What It Tells You |
|--------|-------------------|
| Cycle time | How long from ready to done |
| WIP count | How many items in progress |
| Block time | How long items stay blocked |
| PR age | How long PRs wait for review |

---

**Navigation:** [Quick Start Index](00-index.md) | [↑ Framework Home](../README.md)
