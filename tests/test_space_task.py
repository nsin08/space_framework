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

    def test_verification_is_recorded_and_exposed_by_status(self):
        self.start()
        checkpoint = self.cli("checkpoint", "42-pdf", "--revision", "1",
                              "--handoff", "Check the scanned fixture")
        self.assertEqual(checkpoint["handoff"], "Check the scanned fixture")
        result = self.cli("verify", "42-pdf", "--revision", "2", "--label", "Unit tests",
                          "--", sys.executable, "-c", "print('check output')")
        latest = self.cli("status", "42-pdf")["latest_verification"]
        self.assertEqual(result["revision"], 3)
        self.assertEqual(result["state"], "in-progress")
        self.assertEqual(result["evidence"][-1], latest)
        self.assertEqual(latest["verification"]["outcome"], "passed")
        self.assertEqual(latest["freshness"], "same-commit")
        self.assertEqual(self.cli("resume", "42-pdf")["handoff"], "Check the scanned fixture")

    def test_failed_checks_and_changed_checkout_are_recorded(self):
        self.start()
        for revision, label, code, outcome, timeout in (
            (1, "Failure", "raise SystemExit(7)", "failed", "30"),
            (2, "Mutation", "open('generated.txt', 'w').write('changed')", "checkout-changed", "30"),
            (3, "Slow", "import time; time.sleep(5)", "timed-out", "1"),
        ):
            with self.subTest(outcome=outcome):
                result = subprocess.run(
                    [sys.executable, str(CLI), "verify", "42-pdf", "--revision", str(revision),
                     "--label", label, "--timeout", timeout, "--", sys.executable, "-c", code],
                    cwd=self.root, capture_output=True, text=True,
                )
                self.assertEqual(result.returncode, 1, result.stderr)
                saved = self.cli("status", "42-pdf")["latest_verification"]
                self.assertEqual(saved["verification"]["outcome"], outcome)
                self.assertEqual(self.cli("status", "42-pdf")["revision"], revision + 1)
                if outcome == "failed":
                    self.assertEqual(saved["verification"]["exit_code"], 7)
                elif outcome == "checkout-changed":
                    self.assertEqual(saved["freshness"], "changed-during-verification")

    def test_stale_verification_does_not_run_command(self):
        self.start()
        self.cli("checkpoint", "42-pdf", "--revision", "1")
        self.assertIn("revision changed", self.cli(
            "verify", "42-pdf", "--revision", "1", "--label", "Stale", "--", sys.executable,
            "-c", "open('unexpected.txt', 'w').close()", success=False,
        ))
        self.assertFalse((self.root / "unexpected.txt").exists())

    def test_rejects_path_ids_and_unsupported_records(self):
        self.assertIn("lowercase task ID", self.cli("resume", "../42-pdf", success=False))
        self.start()
        (self.root / TASK).write_text('{"version": 2, "id":"42-pdf"}', encoding="utf-8")
        self.assertIn("unsupported task record", self.cli("resume", "42-pdf", success=False))
