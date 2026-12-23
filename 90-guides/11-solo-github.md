# Solo Mode on GitHub

Phase 2 adds an opt-in pull request lifecycle for repositories using Solo Mode.
The workflow reports `in-progress`, `verification`, `ready-for-acceptance`, or
`done` and publishes the result to the PR head commit. The owner merges through
GitHub after acceptance and the required checks pass.

## Set up a Solo repository

The [Solo installer](13-solo-installation.md) can copy the tools and optional workflow below.

1. Review and commit the [Solo profile](../60-examples/solo-profile.yaml) as
   `.context/framework/profile.yaml` on the intended target branch. Set the
   correct owner login.
2. Put `scripts/space_policy.py`, `scripts/space_solo_gate.py`, and
   `scripts/requirements-policy.txt` on the target branch. Copy the
   [Solo workflow](../60-examples/solo-policy-workflow.yml) to
   `.github/workflows/solo-policy.yml` on the target and default branches.
   GitHub uses the copy on the default branch for PR comment events.
3. Open a test PR and confirm that GitHub publishes `space/solo/develop`
   for a target named `develop`. On that target, require the matching status
   from GitHub Actions, require PRs, require the branch to be up to date,
   and keep your ordinary CI checks required. Use only the Solo-compatible
   approval settings on the branches you explicitly opt in.
4. Restrict who can modify policy and publish statuses on the repository.
   Use a unique head commit for each PR. GitHub commit statuses apply to a SHA
   and context, so a status for a reused SHA and target can carry over.
   This workflow supports ordinary PR merges and does not handle merge queues.

The installer still installs the original Team workflow set. Teams can continue
using their existing branch protection, approvals, and CI configuration.

## Deliver a change

- **Low risk.** A PR can omit the linked issue. Provide evidence for the checks
  that apply.
- **Medium risk.** Add one standalone `Closes #N` line for an existing issue
  in this repository. Run tests and record the results.
- **High risk.** Also have the owner post a standalone `space authorize` comment
  on the linked issue before opening the PR. Record the design, rollback plan,
  and AI review. For a sensitive change that paths alone cannot identify, add
  a standalone `Risk: high` line to the PR description.

Only the configured GitHub owner can post an acceptance for the exact head SHA.
Review evidence and CI, then post a PR conversation comment using this format.
Medium risk needs `Tests`. High risk needs all fields shown.

```text
space accept FULL_HEAD_SHA
Evidence: Reviewed the change against the issue acceptance criteria
Tests: Link to checks or test results
Design: Link to the agreed approach
Rollback: Steps to revert or recover
AI review: Link or summary of the review
```

For a low-risk change, keep the command and `Evidence` line. To withdraw
acceptance, post `space request-changes FULL_HEAD_SHA` in the PR conversation.
A new head commit needs fresh acceptance. GitHub re-evaluates on PR changes
and PR comment changes. After changing authorization on the linked issue,
rerun the check or post a PR comment to trigger a fresh evaluation.

The check validates owner identity, commit identity, issue linkage and evidence
fields. The owner's comment attests to the evidence. Use native required CI
to verify actual test outcomes. The issue comment timestamp establishes
authorization before PR creation. The workflow cannot prove when local work began.

[GitHub ruleset configuration](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets)
