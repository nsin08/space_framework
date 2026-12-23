import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

from scripts.space_policy import PROFILE, evaluate, parse_profile


ROOT = Path(__file__).resolve().parents[1]
SOLO = (ROOT / "60-examples/solo-profile.yaml").read_text(encoding="utf-8")


class PolicyTests(unittest.TestCase):
    def test_team_default(self):
        for target, required in (("main", 2), ("develop", 1), ("release/v1", 2), ("hotfix/a", 1)):
            with self.subTest(target=target):
                result = evaluate(parse_profile(None), ["README.md"], target)
                self.assertEqual(result["mode"], "team")
                self.assertEqual(result["independent_reviews"], required)
                self.assertTrue(result["pull_request_required"])

    def test_solo_risk_levels(self):
        profile = parse_profile(SOLO)
        low = evaluate(profile, ["docs/tutorial.md"], "main")
        self.assertFalse(low["issue_required"])
        self.assertFalse(low["pull_request_required"])
        self.assertTrue(low["human_acceptance_required"])
        self.assertEqual(low["independent_reviews"], 0)
        medium = evaluate(profile, ["src/api.py"], "main")
        self.assertTrue(medium["pull_request_required"])
        self.assertEqual(medium["risk"], "medium")
        self.assertTrue(medium["evidence_required"])
        for path in [PROFILE, ".github/workflows/a.yml", "src/auth/key.py",
                     "deploy/app", "db/schema/index.sql", "infra/main.tf", "migrations/001.sql"]:
            with self.subTest(path=path):
                high = evaluate(profile, ["README.md", path], "main", "low")
                self.assertEqual(high["risk"], "high")
                self.assertTrue(high["owner_authorization_before_work"])
                self.assertTrue(high["rollback_plan_required"])
                self.assertFalse(high["ai_merge_allowed"])
                self.assertFalse(high["ai_release_allowed"])
        self.assertEqual(evaluate(profile, ["README.md"], "main", "high")["risk"], "high")

    def test_invalid_config_is_rejected(self):
        for text in ["", "version: 1\nmode: solo", SOLO + "mode: team\n",
                     SOLO + "allow_ai_merge: true\n", SOLO.replace("solo", "single"),
                     SOLO.replace("version: 1", "version: true"), "bad: [",
                     SOLO.replace("deploy/**", "../deploy/**")]:
            with self.subTest(text=text), self.assertRaises((ValueError, yaml.YAMLError)):
                parse_profile(text)

    def test_proposal_cannot_choose_its_own_policy(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)

            def git(*args):
                subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=test@example.org",
                                "-c", "commit.gpgsign=false", *args], cwd=root, check=True,
                               capture_output=True)

            def report():
                output = subprocess.check_output(
                    [sys.executable, str(ROOT / "scripts/space_policy.py")], cwd=root
                )
                return json.loads(output)

            git("init", "-b", "main")
            git("commit", "--allow-empty", "-m", "Initial")
            git("switch", "-c", "proposal")
            profile = root / PROFILE
            profile.parent.mkdir(parents=True)
            profile.write_text(SOLO, encoding="utf-8")
            git("add", "--force", PROFILE)
            git("commit", "-m", "Propose solo")
            self.assertEqual(report()["mode"], "team")
            self.assertEqual(report()["risk"], "high")
            git("switch", "main")
            git("merge", "--ff-only", "proposal")
            git("switch", "-c", "change")
            (root / "README.md").write_text("Help", encoding="utf-8")
            git("add", "README.md")
            git("commit", "-m", "Docs")
            self.assertEqual(report()["mode"], "solo")
            self.assertEqual(report()["risk"], "low")

    def test_default_install_preserves_workflow_set(self):
        with tempfile.TemporaryDirectory() as directory:
            subprocess.run([sys.executable, str(ROOT / "scripts/install_framework.py"),
                            "--source-root", str(ROOT), "--repo-root", directory],
                           check=True, capture_output=True)
            installed = Path(directory) / ".github/workflows"
            expected = {path.name for path in (ROOT / "70-enforcement").glob("*.yml")
                        if path.name != "18-github-workflow.yml"}
            self.assertEqual(len(expected), 17)
            self.assertEqual({path.name for path in installed.iterdir()}, expected)
