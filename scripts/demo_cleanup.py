#!/usr/bin/env python3
"""Cleanup demo artifacts created by the end-to-end walkthrough."""

from __future__ import annotations

import subprocess


def run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=False)


def main() -> None:
    issue_ids = ["16", "17"]
    release_tag = "v0.2.0"
    branch_name = "demo/health-endpoint"

    for issue_id in issue_ids:
        run(
            [
                "gh",
                "issue",
                "close",
                issue_id,
                "--repo",
                "nsin08/space_framework",
                "--comment",
                "Demo cleanup.",
            ]
        )

    run(
        [
            "gh",
            "release",
            "delete",
            release_tag,
            "--repo",
            "nsin08/space_framework",
            "--yes",
        ]
    )
    run(["git", "tag", "-d", release_tag])
    run(["git", "push", "origin", f":refs/tags/{release_tag}"])

    run(["git", "branch", "-D", branch_name])
    run(["git", "push", "origin", "--delete", branch_name])


if __name__ == "__main__":
    main()
