import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


CLI = Path(__file__).resolve().parents[1] / "scripts/space_task.py"
TASK = ".context/project/solo/tasks/42-pdf.json"


class TaskTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name) / "repo"
        self.root.mkdir()
        self.git("init", "-b", "main")
        self.git("commit", "--allow-empty", "-m", "Initial")

    def git(self, *args):
        subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=test@example.org",
                        "-c", "commit.gpgsign=false", *args], cwd=self.root, check=True,
                       capture_output=True)

    def cli(self, *args, success=True, root=None):
        result = subprocess.run([sys.executable, str(CLI), *args], cwd=root or self.root,
                                capture_output=True, text=True)
        if not success:
            self.assertEqual(result.returncode, 2, result.stderr)
            return result.stderr
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def start(self):
        return self.cli("start", "42-pdf", "--title", "Scan PDFs", "--issue", "#42",
                        "--next", "Add sample fixture")

    def test_handoff_survives_clone_with_verification_context(self):
        self.assertEqual(self.cli("status"), [])
        self.start()
        record = self.cli("checkpoint", "42-pdf", "--revision", "1", "--next", "Run integration",
                          "--completed", "Add fixture", "--decision", "Use local OCR",
                          "--evidence", "Unit tests passed")
        self.assertEqual(record["evidence"][0]["freshness"], "same-commit")
        self.assertEqual(self.cli("status")[0]["revision"], 2)
        self.git("add", TASK)
        self.git("commit", "-m", "Share handoff")
        clone = self.root.parent / "new-session"
        self.git("clone", str(self.root), str(clone))
        handoff = self.cli("resume", "42-pdf", root=clone)
        self.assertEqual(handoff["next_action"], "Run integration")
        self.assertEqual(handoff["decisions"], ["Use local OCR"])
        self.assertEqual(handoff["completed"], ["Add fixture"])
        self.assertEqual(handoff["issue"], "#42")
        self.assertEqual(handoff["evidence"][0]["freshness"], "same-source")

        (self.root / "source.txt").write_text("new input", encoding="utf-8")
        dirty = self.cli("resume", "42-pdf")
        self.assertEqual(dirty["evidence"][0]["freshness"], "unconfirmed-working-tree")
        self.git("add", "source.txt")
        self.git("commit", "-m", "Change source")
        self.assertEqual(self.cli("resume", "42-pdf")["evidence"][0]["freshness"],
                         "different-source")

    def test_rejects_duplicate_stale_and_concurrent_updates(self):
        self.start()
        self.assertIn("already exists", self.cli("start", "42-pdf", "--title", "Other",
                                                 "--next", "Start", success=False))
        self.cli("checkpoint", "42-pdf", "--revision", "1", "--blocker", "Needs fixture",
                 "--state", "blocked")
        original = (self.root / TASK).read_bytes()
        self.assertIn("revision changed", self.cli("checkpoint", "42-pdf", "--revision", "1",
                                                   "--next", "Overwrite", success=False))
        lock = (self.root / TASK).with_name(".42-pdf.lock")
        lock.mkdir()
        self.assertIn("locked", self.cli("checkpoint", "42-pdf", "--revision", "2", success=False))
        self.assertEqual((self.root / TASK).read_bytes(), original)
        lock.rmdir()
        result = self.cli("checkpoint", "42-pdf", "--revision", "2", "--clear-blockers",
                          "--state", "in-progress")
        self.assertEqual(result["blockers"], [])

    def test_rejects_path_ids_and_unsupported_records(self):
        self.assertIn("lowercase task ID", self.cli("resume", "../42-pdf", success=False))
        self.start()
        (self.root / TASK).write_text('{"version": 2, "id":"42-pdf"}', encoding="utf-8")
        self.assertIn("unsupported task record", self.cli("resume", "42-pdf", success=False))
