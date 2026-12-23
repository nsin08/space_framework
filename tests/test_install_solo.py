import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import space_policy

# The installer also runs directly from the scripts directory.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from scripts import install_solo


ROOT = Path(__file__).resolve().parents[1]


class SoloInstallationTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.target = Path(directory.name) / "target"
        self.source = Path(directory.name) / "source"
        self.target.mkdir()
        for name in (*install_solo.TOOLS, install_solo.WORKFLOW_TEMPLATE):
            path = self.source / name
            path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, path)

    def install(self, *, owner="nsin08", github=False, dry_run=False):
        return install_solo.install(self.source, self.target, owner, github, dry_run)

    def test_cli_dry_run_and_opt_in_workflow(self):
        cli = [sys.executable, str(ROOT / "scripts/install_solo.py"), "--source-root",
               str(self.source), "--repo-root", str(self.target), "--owner", "nsin08"]
        result = subprocess.run([*cli, "--dry-run", "--github"], check=True, capture_output=True)
        self.assertIn(b"create .github/workflows/solo-policy.yml", result.stdout)
        self.assertEqual(list(self.target.iterdir()), [])
        self.install()
        self.assertFalse((self.target / install_solo.WORKFLOW).exists())
        self.assertTrue(all(action == "keep" for action in self.install(owner=None).values()))
        self.install(owner=None, github=True)
        self.assertTrue((self.target / install_solo.WORKFLOW).is_file())
        self.assertIn(install_solo.WORKFLOW, self.install(owner=None))

    def test_upgrade_preserves_team_workflows_profile_and_task_records(self):
        subprocess.run([sys.executable, str(ROOT / "scripts/install_framework.py"),
                        "--source-root", str(ROOT), "--repo-root", str(self.target)],
                       check=True, capture_output=True)
        workflow_dir = self.target / ".github/workflows"
        before = {path.name: path.read_bytes() for path in workflow_dir.iterdir()}
        self.assertEqual(len(before), 17)
        self.install(github=True)
        profile = self.target / space_policy.PROFILE
        profile.write_text("version: 1\nmode: solo\nowner: nsin08\nhigh_risk_paths: ['deploy/**']\n",
                           encoding="utf-8")
        task = self.target / ".context/project/solo/tasks/example.json"
        subprocess.run(["git", "init", "-b", "main"], cwd=self.target, check=True, capture_output=True)
        subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=test@example.org",
                        "-c", "commit.gpgsign=false", "commit", "--allow-empty", "-m", "Initial"],
                       cwd=self.target, check=True, capture_output=True)
        task_cli = [sys.executable, "scripts/space_task.py"]
        subprocess.run([*task_cli, "start", "example", "--title", "Existing handoff",
                        "--next", "Resume after upgrade"], cwd=self.target, check=True,
                       capture_output=True)
        prior_profile, prior_task = profile.read_bytes(), task.read_bytes()

        managed = install_solo.TOOLS[0]
        upgraded = b"# upgraded\n" + (self.source / managed).read_bytes()
        (self.source / managed).write_bytes(upgraded)
        with (self.target / managed).open("wb") as stream:
            stream.write((ROOT / managed).read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
        actions = self.install(owner=None)
        self.assertEqual(actions[managed], "update")
        self.assertEqual((self.target / managed).read_bytes(), upgraded.replace(b"\r\n", b"\n"))
        self.assertEqual(profile.read_bytes(), prior_profile)
        self.assertEqual(task.read_bytes(), prior_task)
        handoff = subprocess.check_output([*task_cli, "resume", "example"], cwd=self.target)
        self.assertEqual(json.loads(handoff)["next_action"], "Resume after upgrade")
        self.assertEqual({name: (workflow_dir / name).read_bytes() for name in before}, before)

    def test_conflict_aborts_all_updates_and_team_profile_is_preserved(self):
        profile = self.target / space_policy.PROFILE
        profile.parent.mkdir(parents=True)
        team = b"version: 1\nmode: team\n"
        profile.write_bytes(team)
        with self.assertRaisesRegex(ValueError, "Team Mode"):
            self.install()
        self.assertEqual(profile.read_bytes(), team)
        self.assertFalse((self.target / install_solo.TOOLS[0]).exists())

        profile.write_bytes(b"version: 1\nmode: solo\nowner: nsin08\n")
        self.install()
        unchanged, conflict = install_solo.TOOLS[:2]
        before = (self.target / unchanged).read_bytes()
        (self.source / unchanged).write_bytes(b"# upstream change\n")
        (self.target / conflict).write_bytes(b"# local customization\n")
        manifest = self.target / install_solo.MANIFEST
        old_manifest = manifest.read_bytes()
        with self.assertRaisesRegex(ValueError, conflict):
            self.install()
        self.assertEqual((self.target / unchanged).read_bytes(), before)
        self.assertEqual(manifest.read_bytes(), old_manifest)

    def test_interrupted_upgrade_retries_same_payload(self):
        self.install()
        first, second = install_solo.TOOLS[:2]
        for name in (first, second):
            (self.source / name).write_bytes(b"# upstream update\n")
        real_write = install_solo.write_bytes

        def interrupt(path, data, **kwargs):
            if path == self.target / second:
                raise OSError("simulated failure")
            return real_write(path, data, **kwargs)

        with patch.object(install_solo, "write_bytes", side_effect=interrupt):
            with self.assertRaisesRegex(OSError, "simulated failure"):
                self.install()
        manifest = self.target / install_solo.MANIFEST
        self.assertIn("pending", json.loads(manifest.read_text(encoding="utf-8")))
        self.assertEqual(self.install()[first], "keep")
        self.assertEqual((self.target / second).read_bytes(), b"# upstream update\n")
        self.assertNotIn("pending", json.loads(manifest.read_text(encoding="utf-8")))

    def test_manual_install_can_be_adopted_without_overwrite(self):
        for name in install_solo.TOOLS:
            path = self.target / name
            path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(self.source / name, path)
        actions = self.install()
        self.assertTrue(all(actions[name] == "keep" for name in install_solo.TOOLS))
