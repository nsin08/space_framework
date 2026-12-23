"""Install or upgrade the opt-in Solo tools in a target checkout."""
import argparse
import hashlib
import json
import os
from contextlib import contextmanager
from pathlib import Path
from tempfile import NamedTemporaryFile

import yaml

from space_policy import PROFILE, parse_profile


MANIFEST = ".context/framework/solo-install.json"
TOOLS = (
    "scripts/space_policy.py",
    "scripts/space_solo_gate.py",
    "scripts/space_task.py",
    "scripts/requirements-policy.txt",
)
WORKFLOW = ".github/workflows/solo-policy.yml"
WORKFLOW_TEMPLATE = "60-examples/solo-policy-workflow.yml"


def file_path(root, name):
    path = root / name
    if path.resolve() != path:
        raise ValueError(f"Symlinks are unsupported at {name}")
    if path.exists() and not path.is_file():
        raise ValueError(f"Expected a file at {name}")
    return path


def read_bytes(path):
    return path.read_bytes().replace(b"\r\n", b"\n") if path.exists() else None


def digest(data):
    return hashlib.sha256(data).hexdigest() if data is not None else None


def write_bytes(path, data, *, exclusive=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        temporary = Path(stream.name)
        try:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        except BaseException:
            stream.close()
            temporary.unlink(missing_ok=True)
            raise
    try:
        if exclusive:
            os.link(temporary, path)
        else:
            temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def write_manifest(path, manifest):
    data = json.dumps(manifest, indent=2, sort_keys=True) + "\n"
    write_bytes(path, data.encode("utf-8"))


def read_manifest(path):
    data = read_bytes(path)
    if data is None:
        return {"version": 1, "files": {}}
    manifest = json.loads(data)
    allowed = {*TOOLS, WORKFLOW}
    if (
        not isinstance(manifest, dict) or type(manifest.get("version")) is not int
        or manifest["version"] != 1
        or not isinstance(manifest.get("files"), dict)
        or not set(manifest["files"]) <= allowed
        or ("pending" in manifest and (
            not isinstance(manifest["pending"], dict)
            or not set(manifest["pending"]) <= allowed
        ))
    ):
        raise ValueError("Invalid or unsupported Solo installer manifest")
    return manifest


def plan_install(source, target, owner, github):
    manifest_path = file_path(target, MANIFEST)
    manifest = read_manifest(manifest_path)
    previous = manifest["files"]
    pending = manifest.get("pending")
    sources = {name: name for name in TOOLS}
    if github or WORKFLOW in previous or (pending and WORKFLOW in pending):
        sources[WORKFLOW] = WORKFLOW_TEMPLATE

    payloads = {name: read_bytes(file_path(source, origin)) for name, origin in sources.items()}
    missing = [name for name, data in payloads.items() if data is None]
    if missing:
        raise ValueError("Source installation files missing: " + ", ".join(missing))
    desired = {name: digest(data) for name, data in payloads.items()}
    if pending is not None and pending != desired:
        raise ValueError("Finish the interrupted installation with the same source revision and options")

    profile_path = file_path(target, PROFILE)
    profile_data = read_bytes(profile_path)
    if profile_data is None:
        if not owner:
            raise ValueError("Provide --owner for a new Solo profile")
        new_profile = f"version: 1\nmode: solo\nowner: {json.dumps(owner)}\n".encode("utf-8")
        parse_profile(new_profile.decode("utf-8"))
    else:
        profile = parse_profile(profile_data.decode("utf-8"))
        if profile["mode"] != "solo":
            raise ValueError("Existing profile selects Team Mode. Review any Solo migration separately")
        if owner and owner.casefold() != profile["owner"].casefold():
            raise ValueError("Existing Solo profile has a different owner")
        new_profile = None

    actions = {}
    conflicts = []
    prior_contents = {}
    for name, expected in desired.items():
        current = digest(read_bytes(file_path(target, name)))
        prior_contents[name] = current
        if current == expected:
            actions[name] = "keep"
        elif current == previous.get(name):
            actions[name] = "create" if current is None else "update"
        else:
            conflicts.append(name)

    if conflicts:
        raise ValueError("Local edits, deletions or unmanaged files conflict: " + ", ".join(conflicts))
    actions[PROFILE] = "keep" if new_profile is None else "create"
    return manifest, desired, payloads, new_profile, actions, prior_contents


@contextmanager
def install_lock(path):
    lock = path.with_name(".solo-install.lock")
    lock.parent.mkdir(parents=True, exist_ok=True)
    try:
        lock.mkdir()
    except FileExistsError:
        raise ValueError("Another Solo install holds the lock") from None
    try:
        yield
    finally:
        lock.rmdir()


def install(source, target, owner, github, dry_run):
    if dry_run:
        return plan_install(source, target, owner, github)[4]
    plan_install(source, target, owner, github)
    manifest_path = file_path(target, MANIFEST)
    with install_lock(manifest_path):
        manifest, desired, payloads, profile, actions, prior_contents = plan_install(
            source, target, owner, github
        )
        final_manifest = {"version": 1, "files": desired}
        if manifest != final_manifest or any(action != "keep" for action in actions.values()):
            write_manifest(manifest_path, dict(manifest, pending=desired))
            for name, data in payloads.items():
                if actions[name] != "keep":
                    path = file_path(target, name)
                    if digest(read_bytes(path)) != prior_contents[name]:
                        raise ValueError(f"File changed after preflight: {name}")
                    write_bytes(path, data)
            if profile is not None:
                write_bytes(file_path(target, PROFILE), profile, exclusive=True)
            write_manifest(manifest_path, final_manifest)
        return actions


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--repo-root", type=Path, default=Path.cwd())
    parser.add_argument("--owner", help="GitHub login for a new Solo profile")
    parser.add_argument("--github", action="store_true", help="Install the optional Solo workflow")
    parser.add_argument("--dry-run", action="store_true", help="Preview the installation without writing")
    args = parser.parse_args()
    try:
        target = args.repo_root.resolve(strict=True)
        if not target.is_dir():
            raise ValueError("Expected a target directory")
        actions = install(args.source_root.resolve(), target, args.owner, args.github, args.dry_run)
        for name, action in actions.items():
            print(f"{action:6} {name}")
        if WORKFLOW in actions:
            print("Configure the required Solo status on the opted-in target branch in GitHub.")
            if (target / ".github/workflows/08-branch-protection.yml").exists():
                print("Team checks are present. Review required checks and approvals for the Solo target.")
    except (ValueError, OSError, yaml.YAMLError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
