# Solo mode policy preview

Phase 1 reports requirements locally. Team remains the default. Existing Actions,
branch rules, and merge permissions continue to apply in both modes.

## Try a proposed profile

Run from the repository root with Python 3.11 and Git. Install the policy CLI
dependency in your virtual environment.

```sh
python -m pip install -r scripts/requirements-policy.txt
python scripts/space_policy.py --base develop
python scripts/space_policy.py --base develop --preview 60-examples/solo-profile.yaml
```

The report includes the base and head commits, risk per path, overall risk and
requirements. Preview explicitly simulates a file from disk. Use it for planning.
A successful exit means the policy evaluated successfully. It provides no evidence
that the required checks passed. Invalid configuration or Git inputs exit with 2.

## Evaluate planned work

Use an up-to-date local target branch. The CLI compares the merge base to HEAD
and adds any paths supplied on the command line. Pass staged, unstaged or new
paths explicitly. On a clean target branch, give at least one planned path.

```sh
python scripts/space_policy.py --base develop --preview 60-examples/solo-profile.yaml docs/setup.md
python scripts/space_policy.py --base develop --risk high src/api.py
```

## Adopt a profile

Copy [the example](../60-examples/solo-profile.yaml) to
`.context/framework/profile.yaml` and set the owner's GitHub login. Review that
change under the existing policy. The CLI reads the committed profile from the
target branch, so the new mode takes effect after the profile lands there.
Use `version: 1` and `mode: team` to opt back into team policy.
Only trusted users should choose the target branch and evaluator revision.

| Solo risk | Examples | Requirements |
| --- | --- | --- |
| Low | Root or guide Markdown and reStructuredText | Applicable checks, evidence, owner acceptance |
| Medium | Ordinary implementation changes | Also issue, separate branch, PR and tests. AI review recommended |
| High | Policy, workflows, authentication, infrastructure, migrations | Also prior owner authorization, design, rollback plan and AI review |

The highest risk wins. Use `--risk` to raise the minimum for sensitive operations
that filenames cannot identify. Optional `high_risk_paths` entries add
case-insensitive Python fnmatch patterns against repository-relative paths.
An asterisk can span path separators. Built-in rules always apply.

Solo requires zero independent reviewers. The owner accepts the work and retains
merge and release authority. AI review is advisory evidence. Team review counts
follow the existing target branch rules. A null requirement defers to team policy.

Run the regression suite with `python -m unittest discover -s tests -v`.

For PR checks and owner acceptance, see [Solo Mode on GitHub](11-solo-github.md).

For saving and resuming task context, see [Persistent Solo task handoffs](12-solo-handoffs.md).

For repeatable adoption and upgrades, see [Install and upgrade Solo Mode](13-solo-installation.md).
