# Slash Commands: Test Strategy

This document defines how to test `/commands` in a way that is deterministic, cross-shell, and safe for downstream repos.

---

## Goals

- Prove command behavior is **deterministic** (same input → same result).
- Prevent regressions in **parsing**, **RBAC**, **state/label rules**, and **side effects**.
- Support multiple environments: **Windows PowerShell**, **WSL bash**, **macOS zsh**.
- Keep tests runnable without requiring org-specific GitHub features (Teams/Projects v2).

---

## Test Levels (recommended)

### L0 — Parser unit tests (pure)

**What:** tokenize + parse comment text into `{command, args, flags}`.

**Covers:**
- Single and multiple commands in one comment
- Quoted strings (`title:"Add rate limiting"`)
- Key/value args (`type:story state:approved assignee:@nsin08 epic:#31`)
- Invalid syntax and helpful error output

**Pass criteria:** no network; stable AST output; strict error messages.

### L1 — Policy/RBAC unit tests (pure)

**What:** role resolution + authorization decisions.

**Covers:**
- Role resolution order (portable): repo permissions → CODEOWNERS → assignee/author
- Deny self-approval and other governance rules
- “Role workflow” rules (PO can create story; CodeOwner can deploy; etc.)

**Pass criteria:** no GitHub API required; stable allow/deny outcomes.

### L2 — Handler unit tests (mock GitHub API)

**What:** command handlers that produce side effects (labels, assignees, comments).

**Covers:**
- Correct add/remove label sets (`type:*`, `state:*`)
- Idempotency (re-run doesn’t duplicate labels/comments)
- Fail-fast behavior (no partial side effects on validation failure)

**Pass criteria:** all GitHub calls mocked; verify intended calls and payloads.

### L3 — Workflow integration tests (CI, dry-run)

**What:** run the GitHub Action entrypoint with **fixture event payloads**.

**Covers:**
- `issue_comment` events for `/help`, `/status`, `/create_issue`
- Permissions errors (read-only token), missing labels, missing templates

**Pass criteria:** produces a single structured result comment body (or artifact) in dry-run mode.

### L4 — E2E tests (sandbox repo)

**What:** run against a dedicated sandbox repo to validate real behavior.

**Covers:**
- Create issue, apply labels, set assignee, validate invariants
- Regression checks on GitHub-hosted runners

**Pass criteria:** real GitHub objects created/updated; automated cleanup or prefixed titles (e.g., `[e2e] ...`).

---

## Cross-Shell Testing (local wrappers)

For local execution (developer/agent machine), test the same scenario on:
- Windows PowerShell: `scripts/create-issue.ps1`
- WSL bash / macOS zsh: `scripts/create-issue.sh`
 - Local `/command` runner: `30-commands/05-local-agent-runner.md`

**Recommended approach:**
- Keep a shared “scenario file” (inputs) and run it from both shells.
- Verify outputs with `gh issue view --json ...` and compare key fields:
  - `title`
  - `labels` includes exactly one `type:*` and one `state:*`
  - `assignees` contains expected logins
  - `body` contains `<!-- space_framework:create_issue ... -->` header

---

## Determinism Rules (must-haves)

- Each command MUST emit a machine-readable marker in the result (comment or body):
  - Example header: `<!-- space_framework:create_issue ... -->`
- Each handler MUST be idempotent:
  - Applying labels twice should not duplicate work or produce different results.
- Avoid “best-effort multiple approaches” retries:
  - Validate prerequisites first; if missing, fail with a single actionable error.

---

## Minimal Acceptance Tests (Phase 1 starter set)

- `/help` returns available commands for the actor role.
- `/status issue #N` returns type/state/assignee/linked PR/checks summary.
- `/create_issue type:story title:"..." state:approved assignee:@me` creates an issue and applies governance labels.
