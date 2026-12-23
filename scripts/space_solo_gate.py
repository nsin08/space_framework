"""Evaluate a Solo pull request from GitHub metadata and trusted base policy."""
import argparse
import json
import re
import subprocess

from space_policy import RISKS, base_profile, evaluate, git


def github(*args):
    output = subprocess.check_output(["gh", "api", *args], encoding="utf-8")
    return json.loads(output)


def comments(repo, number):
    return github("--paginate", "--slurp", f"repos/{repo}/issues/{number}/comments?per_page=100")


def owner_comment(comment, owner):
    user = comment.get("user") or {}
    return user.get("type") == "User" and user.get("login", "").casefold() == owner.casefold()


def lifecycle(policy, pr, discussion, authorization):
    """Return the current Solo state and the requirements still outstanding."""
    body = pr.get("body") or ""
    linked = re.findall(r"(?im)^Closes #([1-9]\d*)[ \t]*$", body)
    errors = []
    if policy["issue_required"] and (len(linked) != 1 or not authorization["issue_exists"]):
        errors.append("Link an existing repository issue with one Closes #N line.")
    if policy["owner_authorization_before_work"] and not authorization["recorded"]:
        errors.append("Record owner authorization on the linked issue before opening the PR.")

    if pr["state"] != "open" or pr["draft"]:
        return "in-progress", errors + ["The pull request must be open and ready for review."]
    if errors:
        return "in-progress", errors

    matching = []
    for comment in discussion:
        lines = (comment.get("body") or "").splitlines()
        if lines and owner_comment(comment, policy["owner"]):
            command = lines[0].strip().split()
            if command in (["space", "accept", pr["head"]["sha"]],
                           ["space", "request-changes", pr["head"]["sha"]]):
                matching.append((comment["created_at"], comment["id"], command[1], lines[1:]))
    if not matching:
        return "ready-for-acceptance", ["The configured owner must accept this commit with evidence."]
    _, _, decision, lines = max(matching)
    if decision == "request-changes":
        return "in-progress", ["The owner requested changes at this commit."]
    expected = ["Evidence"]
    if policy["tests"] == "required":
        expected.append("Tests")
    if policy["design_required"]:
        expected.extend(("Design", "Rollback", "AI review"))
    present = {line.partition(":")[0] for line in lines if line.partition(":")[2].strip()}
    missing = [label for label in expected if label not in present]
    if missing:
        return "verification", ["Missing owner-attested fields: " + ", ".join(missing)]
    return "done", []


def linked_issue(repo, pr, owner):
    body = pr.get("body") or ""
    matches = re.findall(r"(?im)^Closes #([1-9]\d*)[ \t]*$", body)
    if len(matches) != 1:
        return {"issue_exists": False, "recorded": False}
    number = int(matches[0])
    # Search the repository issue listing through the exact endpoint. A missing
    # issue is invalid input and an API failure keeps the check from succeeding.
    issue = github(f"repos/{repo}/issues/{number}")
    if "pull_request" in issue:
        return {"issue_exists": False, "recorded": False}
    recorded = any(
        owner_comment(comment, owner)
        and (comment.get("body") or "").strip() == "space authorize"
        and comment["updated_at"] < pr["created_at"]
        for page in comments(repo, number) for comment in page
    )
    return {"issue_exists": True, "recorded": recorded}


def post_status(repo, sha, target, state, description):
    github("--method", "POST", f"repos/{repo}/statuses/{sha}", "-f", f"state={state}",
           "-f", f"context=space/solo/{target}", "-f", f"description={description}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True)
    parser.add_argument("--pr", required=True, type=int)
    args = parser.parse_args()
    repo = args.repo
    endpoint = f"repos/{repo}/pulls/{args.pr}"
    pr = github(endpoint)
    target = pr["base"]["ref"]
    source = pr["head"]["sha"]
    base = pr["base"]["sha"]
    if not all(re.fullmatch(r"[0-9a-f]{40}", sha) for sha in (source, base)):
        raise ValueError("Expected GitHub commit SHAs")
    if git("rev-parse", "HEAD").decode().strip() != base:
        raise ValueError("Checked-out policy differs from the current target revision")
    profile = base_profile(base)
    if profile["mode"] != "solo":
        print("Team profile. Existing team checks apply.")
        return

    post_status(repo, source, target, "pending", "Evaluating Solo policy")
    try:
        git("fetch", "--no-tags", "origin", f"refs/pull/{args.pr}/head")
        if git("rev-parse", "FETCH_HEAD").decode().strip() != source:
            raise ValueError("The pull request changed during evaluation")
        changed = git("diff", "--no-renames", "--name-only", "-z", f"{base}...{source}")
        paths = [path.decode("utf-8") for path in changed.split(b"\0") if path]
        declared = re.findall(r"(?im)^Risk: (low|medium|high)[ \t]*$", pr.get("body") or "")
        risk = max((level.lower() for level in declared), key=RISKS.index, default="low")
        policy = evaluate(profile, paths, target, risk)
        authorization = (linked_issue(repo, pr, policy["owner"]) if policy["issue_required"]
                         else {"issue_exists": False, "recorded": False})
        state, errors = lifecycle(policy, pr, (c for page in comments(repo, args.pr) for c in page),
                                  authorization)
        latest = github(endpoint)
        if any(latest[key] != pr[key] for key in ("base", "head", "body", "state", "draft")):
            raise ValueError("The pull request changed during evaluation")
        print(json.dumps({"risk": policy["risk"], "state": state, "remaining": errors}, indent=2))
        post_status(repo, source, target, "failure" if errors else "success",
                    f"Solo {policy['risk']} risk: {state}")
    except (ValueError, subprocess.CalledProcessError):
        post_status(repo, source, target, "error", "Solo policy could not be evaluated")
        raise


if __name__ == "__main__":
    main()
