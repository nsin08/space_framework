"""Report proposed delivery requirements. This CLI never authorizes a merge."""
import argparse
import json
import re
import subprocess
from fnmatch import fnmatchcase
from pathlib import Path

import yaml


PROFILE = ".context/framework/profile.yaml"
RISKS = ("low", "medium", "high")
SENSITIVE = ("auth", "security", "infra", "infrastructure", "migrations")
POLICY_FILES = (
    ".github/**", ".context/framework/**", "70-enforcement/**", "20-rules/**",
    "scripts/space_policy.py", "scripts/space_solo_gate.py", "scripts/requirements-policy.txt",
    "scripts/install_framework.py", "scripts/install_solo.py", "60-examples/solo-policy-workflow.yml", "CODEOWNERS",
)


class ProfileLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        mapping = super().construct_mapping(node, deep=deep)
        if len(mapping) != len(node.value):
            raise ValueError("Duplicate profile keys")
        return mapping


def parse_profile(text):
    if text is None:
        return {"mode": "team", "version": 1}
    profile = yaml.load(text, Loader=ProfileLoader)
    if not isinstance(profile, dict):
        raise ValueError("Expected a profile mapping")
    if set(profile) - {"version", "mode", "owner", "high_risk_paths"}:
        raise ValueError("Unknown profile option")
    if type(profile.get("version")) is not int or profile["version"] != 1:
        raise ValueError("Expected profile version 1")
    if profile.get("mode") not in ("team", "solo"):
        raise ValueError("Expected mode team or solo")
    owner = profile.get("owner")
    if "owner" in profile or profile["mode"] == "solo":
        if not isinstance(owner, str) or not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9-]{0,38}", owner):
            raise ValueError("Set owner to a GitHub login")
    patterns = profile.get("high_risk_paths", [])
    if not isinstance(patterns, list) or any(
        not isinstance(pattern, str) or not pattern.strip() or pattern.startswith("/")
        or "\\" in pattern or ".." in pattern.split("/") for pattern in patterns
    ):
        raise ValueError("Expected a list of repository-relative high_risk_paths")
    return profile


def path_risk(path, patterns):
    name = path.casefold()
    if any(part in SENSITIVE for part in name.split("/")):
        return "high"
    if any(fnmatchcase(name, pattern.casefold()) for pattern in patterns):
        return "high"
    if name.endswith((".md", ".rst")) and (
        "/" not in name or name.startswith(("docs/", "90-guides/"))
    ):
        return "low"
    return "medium"


def evaluate(profile, paths, target, requested_risk="low"):
    patterns = (*POLICY_FILES, *profile.get("high_risk_paths", []))
    risks = {path: path_risk(path, patterns) for path in paths}
    risk = max([requested_risk, *risks.values()], key=RISKS.index)
    solo = profile["mode"] == "solo"
    reviews = 2 if target == "main" or target.startswith("release/") else 1
    standard = not solo or risk != "low"
    return {
        "mode": profile["mode"],
        "owner": profile.get("owner"),
        "risk": risk,
        "path_risks": risks,
        "issue_required": standard,
        "separate_branch_required": standard,
        "pull_request_required": standard,
        "independent_reviews": 0 if solo else reviews,
        "owner_authorization_before_work": risk == "high" if solo else None,
        "rollback_plan_required": risk == "high" if solo else None,
        "design_required": risk == "high" if solo else None,
        "ai_review": {"low": "optional", "medium": "recommended", "high": "required"}[risk]
        if solo else "advisory",
        "tests": "required" if standard else "applicable",
        "evidence_required": True,
        "human_acceptance_required": True,
        "ai_merge_allowed": False,
        "ai_release_allowed": False,
    }


def git(*args):
    return subprocess.check_output(["git", *args])


def base_profile(commit):
    entry = git("ls-tree", commit, "--", PROFILE)
    if not entry:
        return parse_profile(None)
    if not entry.startswith((b"100644 blob ", b"100755 blob ")):
        raise ValueError("Profile must be a regular file")
    return parse_profile(git("show", f"{commit}:{PROFILE}").decode("utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default="main", help="Local target branch")
    parser.add_argument("--preview", type=Path, help="Simulate a specific profile file")
    parser.add_argument("--risk", choices=RISKS, default="low", help="Minimum risk by intent")
    parser.add_argument("paths", nargs="*", help="Additional planned repository paths")
    args = parser.parse_args()
    try:
        if git("rev-parse", "--show-prefix").strip():
            raise ValueError("Run from the repository root")
        git("check-ref-format", f"refs/heads/{args.base}")
        base = git("rev-parse", "--verify", f"refs/heads/{args.base}^{{commit}}").decode().strip()
        head = git("rev-parse", "--verify", "HEAD").decode().strip()
        if args.preview:
            profile = parse_profile(args.preview.read_text(encoding="utf-8"))
        else:
            profile = base_profile(base)
        changed = git("diff", "--no-renames", "--name-only", "-z", f"{base}...{head}")
        paths = [item.decode("utf-8") for item in changed.split(b"\0") if item]
        for path in args.paths:
            path = path.replace("\\", "/")
            if any(part in ("", ".", "..") for part in path.split("/")) or re.match(r"^[A-Za-z]:", path):
                raise ValueError("Use repository-relative paths")
            paths.append(path)
        if not paths:
            raise ValueError("No committed changes. Supply planned paths to evaluate.")
        report = evaluate(profile, paths, args.base, args.risk)
        report.update(base=base, head=head, target=args.base, preview=bool(args.preview))
        print(json.dumps(report, indent=2, sort_keys=True))
    except (ValueError, OSError, subprocess.CalledProcessError, yaml.YAMLError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
