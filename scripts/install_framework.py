#!/usr/bin/env python3
import argparse
import shutil
from pathlib import Path


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def copy_file(src: Path, dst: Path) -> None:
    if not src.exists():
        raise FileNotFoundError(f"Missing source file: {src}")
    shutil.copy2(src, dst)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Install space_framework templates and workflows into a target repo."
    )
    parser.add_argument(
        "--source-root",
        default=".",
        help="Path to space_framework repo root (default: current directory).",
    )
    parser.add_argument(
        "--repo-root",
        default=".",
        help="Path to target repo root (default: current directory).",
    )
    args = parser.parse_args()

    source_root = Path(args.source_root).resolve()
    repo_root = Path(args.repo_root).resolve()

    source_templates = source_root / "50-templates"
    source_workflows = source_root / "70-enforcement"
    source_copilot = source_root / "COPILOT-INSTRUCTIONS-TEMPLATE.md"

    target_github = repo_root / ".github"
    target_issue_templates = target_github / "ISSUE_TEMPLATE"
    target_workflows = target_github / "workflows"
    target_pr_template = target_github / "pull_request_template.md"
    target_copilot = target_github / "copilot-instructions.md"

    ensure_dir(target_issue_templates)
    ensure_dir(target_workflows)

    templates = [
        "01-idea.md",
        "02-epic.md",
        "03-story.md",
        "04-task.md",
        "05-dor-checklist.md",
        "06-dod-checklist.md",
    ]
    for name in templates:
        copy_file(source_templates / name, target_issue_templates / name)

    copy_file(source_templates / "05-pull-request.md", target_pr_template)

    if not source_workflows.exists():
        raise FileNotFoundError(f"Missing workflows directory: {source_workflows}")
    for workflow in source_workflows.glob("*.yml"):
        # Rule 13 requires separate CODEOWNERS and routing setup.
        if workflow.name == "18-github-workflow.yml":
            continue
        copy_file(workflow, target_workflows / workflow.name)

    copy_file(source_copilot, target_copilot)

    print(f"Installed templates + workflows into {repo_root}")
    print("Next: edit .github/copilot-instructions.md and verify labels + workflows.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

