"""Save and resume Solo task handoffs in a Git repository."""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from tempfile import NamedTemporaryFile


TASK_DIR = ".context/project/solo/tasks"
STATES = ("in-progress", "blocked", "ready-for-acceptance", "done")


def git(*args):
    return subprocess.check_output(["git", *args])


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def snapshot():
    branch = git("branch", "--show-current").decode("utf-8").strip()
    commit = git("rev-parse", "--verify", "HEAD").decode("ascii").strip()
    changes = git("status", "--porcelain=v1", "-z", "--untracked-files=all", "--",
                  ".", f":(exclude){TASK_DIR}")
    entries = git("ls-tree", "-r", "-z", commit)
    source = hashlib.sha256()
    for entry in entries.split(b"\0"):
        path = entry.partition(b"\t")[2]
        if path and not path.startswith(TASK_DIR.encode("ascii") + b"/"):
            source.update(entry + b"\0")
    return {"branch": branch or None, "commit": commit, "dirty": bool(changes),
            "source_tree": source.hexdigest()}


def task_id(value):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", value) or len(value) > 80:
        raise argparse.ArgumentTypeError("Use a lowercase task ID such as 42-pdf-ingestion")
    if re.fullmatch(r"con|prn|aux|nul|(?:com|lpt)[0-9]", value):
        raise argparse.ArgumentTypeError("Choose a task ID valid on Windows")
    return value


def nonempty(value):
    if not value.strip():
        raise argparse.ArgumentTypeError("Provide nonempty text")
    return value.strip()


@contextmanager
def task_lock(path):
    lock = path.with_name(f".{path.stem}.lock")
    try:
        lock.mkdir()
    except FileExistsError:
        raise ValueError(f"Task {path.stem} is locked by another checkpoint") from None
    try:
        yield
    finally:
        lock.rmdir()


def read_task(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"No task record for {path.stem}")
    record = json.loads(path.read_text(encoding="utf-8"))
    if (
        not isinstance(record, dict) or type(record.get("version")) is not int
        or record["version"] != 1 or record.get("id") != path.stem
        or type(record.get("revision")) is not int or record["revision"] < 1
    ):
        raise ValueError(f"Invalid or unsupported task record for {path.stem}")
    return record


def save_task(path, record):
    tempfile_path = None
    try:
        with NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n", delete=False,
                                prefix=f".{path.stem}-", suffix=".tmp", dir=path.parent) as stream:
            tempfile_path = Path(stream.name)
            json.dump(record, stream, indent=2, ensure_ascii=False)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        tempfile_path.replace(path)
    finally:
        if tempfile_path:
            tempfile_path.unlink(missing_ok=True)


def report(record, current):
    evidence = []
    for item in record["evidence"]:
        observed = item["snapshot"]
        if item.get("verification", {}).get("checkout_changed"):
            freshness = "changed-during-verification"
        elif observed["dirty"] or current["dirty"]:
            freshness = "unconfirmed-working-tree"
        elif observed["source_tree"] != current["source_tree"]:
            freshness = "different-source"
        elif observed["commit"] != current["commit"]:
            freshness = "same-source"
        else:
            freshness = "same-commit"
        evidence.append(dict(item, freshness=freshness))
    return dict(record, evidence=evidence, current_snapshot=current,
                checkout_matches_handoff=current == record["snapshot"] and not current["dirty"])


def run_verification(command, label, timeout, before):
    started = now()
    exit_code = None
    try:
        result = subprocess.run(command, stdout=sys.stderr, timeout=timeout, check=False)
        exit_code = result.returncode
        outcome = "passed" if exit_code == 0 else "failed"
    except subprocess.TimeoutExpired:
        outcome = "timed-out"
    except OSError:
        outcome = "could-not-start"
    after = snapshot()
    checkout_changed = after != before
    if outcome == "passed" and checkout_changed:
        outcome = "checkout-changed"
    return {
        "result": f"{label}: {outcome}",
        "recorded_at": now(),
        "snapshot": before,
        "verification": {
            "label": label,
            "outcome": outcome,
            "exit_code": exit_code,
            "started_at": started,
            "checkout_changed": checkout_changed,
        },
    }, after


def command_parser():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    status = commands.add_parser("status", help="List saved tasks or show one task's status")
    status.add_argument("id", nargs="?", type=task_id)
    for name in ("start", "checkpoint", "resume", "verify"):
        command = commands.add_parser(name)
        command.add_argument("id", type=task_id)
        if name == "start":
            command.add_argument("--title", required=True, type=nonempty)
            command.add_argument("--next", required=True, type=nonempty)
            command.add_argument("--issue", type=nonempty, help="Optional issue reference")
        elif name == "checkpoint":
            command.add_argument("--revision", required=True, type=int, help="Revision from resume")
            command.add_argument("--state", choices=STATES)
            command.add_argument("--next", type=nonempty)
            command.add_argument("--handoff", type=nonempty, help="Summary for the next session")
            command.add_argument("--completed", action="append", type=nonempty, default=[])
            command.add_argument("--decision", action="append", type=nonempty, default=[])
            command.add_argument("--evidence", action="append", type=nonempty, default=[])
            command.add_argument("--blocker", action="append", type=nonempty, default=[])
            command.add_argument("--clear-blockers", action="store_true")
        elif name == "verify":
            command.add_argument("--revision", required=True, type=int, help="Revision from resume")
            command.add_argument("--label", required=True, type=nonempty, help="Check name to store")
            command.add_argument("--timeout", type=int, default=300, help="Timeout in seconds")
            command.epilog = "Put the verification command after --, for example -- python -m unittest."
    return parser


def main():
    parser = command_parser()
    cli_args = sys.argv[1:]
    verification_command = []
    if cli_args[:1] == ["verify"] and "--" in cli_args:
        separator = cli_args.index("--")
        cli_args, verification_command = cli_args[:separator], cli_args[separator + 1:]
    args = parser.parse_args(cli_args)
    if args.command == "verify" and (not verification_command or args.timeout < 1):
        parser.error("Provide a positive timeout and a command after --")
    try:
        if git("rev-parse", "--show-prefix").strip():
            raise ValueError("Run from the repository root")
        root = Path.cwd().resolve()
        directory = root / TASK_DIR
        if directory.resolve() != directory:
            raise ValueError("The task directory must be inside the checkout without symlinks")
        if args.command == "status" and args.id is None:
            records = [read_task(path) for path in sorted(directory.glob("*.json"))]
            print(json.dumps([{key: record[key] for key in ("id", "title", "state", "next_action",
                                                           "revision", "updated_at")}
                              for record in records], indent=2, ensure_ascii=True))
            return

        path = directory / f"{args.id}.json"
        if args.command in ("status", "resume"):
            result = report(read_task(path), snapshot())
            if args.command == "status":
                latest = next((item for item in reversed(result["evidence"])
                               if "verification" in item), None)
                result = {key: result[key] for key in ("id", "title", "state", "revision",
                                                        "next_action", "blockers", "current_snapshot")}
                result["latest_verification"] = latest
            print(json.dumps(result, indent=2, ensure_ascii=True))
            return

        directory.mkdir(parents=True, exist_ok=True)
        verification_failed = False
        with task_lock(path):
            if path.is_symlink():
                raise ValueError("Task records must be regular files")
            current = snapshot()
            timestamp = now()
            if args.command == "start":
                if path.exists():
                    raise ValueError("Task already exists. Use resume or checkpoint.")
                record = {
                    "version": 1, "id": args.id, "title": args.title, "issue": args.issue,
                    "state": "in-progress", "revision": 1, "created_at": timestamp,
                    "next_action": args.next, "completed": [], "decisions": [],
                    "blockers": [], "evidence": [],
                }
            else:
                record = read_task(path)
                if args.revision != record["revision"]:
                    raise ValueError("Task revision changed. Resume before checkpointing again.")
                record["revision"] += 1
                if args.command == "verify":
                    evidence, current = run_verification(
                        verification_command, args.label, args.timeout, current
                    )
                    record["evidence"].append(evidence)
                    timestamp = evidence["recorded_at"]
                    verification_failed = evidence["verification"]["outcome"] != "passed"
                else:
                    update_checkpoint(record, args, current, timestamp)
            record.update(snapshot=current, updated_at=timestamp)
            save_task(path, record)
        print(json.dumps(report(record, current), indent=2, ensure_ascii=True))
        return int(verification_failed)
    except (ValueError, OSError, subprocess.CalledProcessError, KeyError, TypeError) as error:
        parser.error(str(error))


def update_checkpoint(record, args, current, timestamp):
    if args.handoff is not None:
        record["handoff"] = args.handoff
    if args.state is not None:
        record["state"] = args.state
    if args.next is not None:
        record["next_action"] = args.next
    if args.clear_blockers:
        record["blockers"] = []
    for key, additions in (("completed", args.completed), ("decisions", args.decision),
                           ("blockers", args.blocker)):
        record[key] = list(dict.fromkeys([*record[key], *additions]))
    record["evidence"].extend(
        {"result": result, "recorded_at": timestamp, "snapshot": current}
        for result in args.evidence
    )

if __name__ == "__main__":
    sys.exit(main())
