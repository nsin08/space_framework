# Persistent Solo task handoffs

Run the task CLI from the target repository root with Python 3.11 and Git.
For an adopting repository, copy `scripts/space_task.py` into its scripts
directory or run the framework copy by absolute path from the target root.
The task CLI uses Python's standard library and works offline.

```powershell
python scripts/space_task.py start 42-pdf --title "Scanned PDF ingestion" --issue "#42" --next "Add scanned fixture"
python scripts/space_task.py checkpoint 42-pdf --revision 1 --completed "Added fixture" --decision "Use local OCR" --evidence "Unit tests passed" --next "Run integration tests"
python scripts/space_task.py status
python scripts/space_task.py resume 42-pdf
```

`status` lists task IDs, states, and next actions. `resume` returns the complete
handoff as JSON, including decisions, blockers, evidence, the saved branch and
commit, and the current checkout. Use the revision returned by `resume` when
saving the next checkpoint. A stale revision is rejected. Multiple tasks can
be open, and each task has its own ID and revision history in Git.

## Run and record verification

```powershell
python scripts/space_task.py checkpoint 42-pdf --revision 2 --handoff "Read the fixture notes before integration"
python scripts/space_task.py verify 42-pdf --revision 3 --label "Unit tests" -- python -m unittest discover -s tests -v
python scripts/space_task.py status 42-pdf
python scripts/space_task.py resume 42-pdf
```

`status TASK-ID` shows the current checkout and latest recorded verification.
`checkpoint --handoff` stores a summary for the next session, and `resume` includes
that summary and all recorded evidence. Use the current task revision for each write.

`verify` runs one explicitly supplied command from the checkout. Put the
executable and its arguments after `--`. Set `--timeout SECONDS` to override the
300-second default. The task record stores the check label, timestamps, exit code,
outcome, and source snapshot. Command output goes to stderr and the report goes
to stdout as JSON. Use a label without secrets.

Exit code 0 means the command passed and its pre/post checkout snapshots matched.
Exit code 1 means the run recorded a failure, timeout, launch error, or observed
checkout change. Exit code 2 means the invocation or task could not be processed.
Evidence captured with a dirty checkout remains unconfirmed. This command records
local verification. Owner acceptance and required GitHub checks still apply.

## Working with handoffs

- Use `--state blocked --blocker "Waiting for fixture"` to record a blocker.
  Use `--clear-blockers` and `--state in-progress` when work resumes.
- Use `--state ready-for-acceptance` when verification is ready for review
  and `--state done` to record the outcome after acceptance. The local record
  does not submit owner acceptance, change a GitHub issue, or merge a PR.
- Evidence records retain the branch, commit, and cleanliness at the time they
  were saved. `different-source` means tracked content changed outside the task
  directory. `unconfirmed-working-tree` means either snapshot was dirty.
  `same-source` means the tracked content matches across different commits.
  These comparisons describe the recorded source. Rerun checks when the
  environment or other test inputs change.

## Share across sessions

The CLI writes one record per task under `.context/project/solo/tasks/`.
Commit the task's JSON through your normal Git workflow to share it with a new
checkout. Keep secrets and machine-specific scratch notes out of the record.
Local changes outside the task directory, including new non-ignored files,
mark the snapshot dirty. Work that exists only in one checkout must travel
separately before another checkout can resume it.

Checkpoints use a per-task lock and publish the updated record atomically. If
a process terminates before clearing its lock, first verify that no checkpoint
is running. Then remove the task's hidden `.TASK-ID.lock` directory and retry
from `resume`. Commit only the task's JSON file.

The [Solo installer](13-solo-installation.md) also installs this CLI.
