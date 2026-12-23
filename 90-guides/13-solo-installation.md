# Install and upgrade Solo Mode

Run the installer from a trusted copy of the framework with Python 3.11 and
the installer dependency installed in your virtual environment. Point
`--repo-root` at the target checkout.

```powershell
python -m pip install -r scripts/requirements-policy.txt
python scripts/install_solo.py --repo-root D:/projects/my-app --owner my-github-login --dry-run
python scripts/install_solo.py --repo-root D:/projects/my-app --owner my-github-login
```

A fresh install creates the Solo profile and copies the policy evaluator,
PR gate, task CLI, and dependency list. The target's existing Team workflow files
and settings remain in effect. An explicit Team profile requires a separately
reviewed mode change. The installer preserves existing Solo profile settings
and task records.

To add GitHub enforcement, include `--github` in the preview and install
commands. Commit the profile and tools to the intended target branch. Put
the installed workflow on the target and default branches and configure the
required status for the Solo target in GitHub. Where Team checks already
exist, review which checks and approval requirements apply to the Solo target.
The installer prints a reminder when it finds the standard Team branch check.
It makes no GitHub settings changes. [GitHub setup and acceptance](11-solo-github.md)

## Upgrade or adopt a manual install

1. Check out the desired framework release or commit in your source copy.
2. Run `install_solo.py` again with `--dry-run` and the same target. An existing
   profile supplies the owner. A previously managed Solo workflow upgrades
   with the rest of the tools.
3. Review the plan and run without `--dry-run`. Review the target's Git diff
   and commit the managed files and `.context/framework/solo-install.json` together.

The manifest records the installed file hashes and treats LF and CRLF
equivalently. An existing manual copy that matches the selected source can
be adopted in place. To adopt differing manual copies, start with the matching
historical source or reconcile the files explicitly and review the result.
An edited or deleted managed file blocks the upgrade before managed files are
written. Reconcile the reported conflicts in Git.

If an install was interrupted after it started writing, rerun it with the same
source revision and options. The installer can reuse files already written.
If a killed process left `.context/framework/.solo-install.lock`, verify
that no installer is running before removing that empty directory and retrying.
The dry run reports the same file actions without writing a manifest or lock.

[Local task commands](12-solo-handoffs.md)
