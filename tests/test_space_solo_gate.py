import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from space_policy import evaluate
from space_solo_gate import lifecycle, linked_issue


SHA = "a" * 40
OPENED = "2026-12-23T10:00:00Z"


def comment(body, login="owner", kind="User", comment_id=1):
    return {
        "id": comment_id, "body": body, "created_at": "2026-12-23T09:00:00Z",
        "updated_at": "2026-12-23T09:00:00Z", "user": {"login": login, "type": kind},
    }


class SoloGateTests(unittest.TestCase):
    def setUp(self):
        self.pr = {
            "state": "open", "draft": False, "head": {"sha": SHA},
            "body": "Closes #7", "created_at": OPENED,
        }
        self.issue = {"issue_exists": True, "recorded": True}
        self.profile = {"mode": "solo", "owner": "Owner"}

    def test_low_risk_requires_owner_and_current_revision(self):
        policy = evaluate(self.profile, ["README.md"], "develop")
        self.pr["body"] = ""
        acceptance = f"space accept {SHA}\nEvidence: Reviewed the rendered guide."
        invalid = [comment(acceptance, login="other"), comment(acceptance, kind="Bot"),
                   comment(acceptance.replace(SHA, "b" * 40))]
        self.assertEqual(lifecycle(policy, self.pr, invalid, {})[0], "ready-for-acceptance")
        self.assertEqual(lifecycle(policy, self.pr, [comment(acceptance)], {}), ("done", []))
        self.pr["draft"] = True
        self.assertEqual(lifecycle(policy, self.pr, [comment(acceptance)], {})[0], "in-progress")

    def test_medium_and_high_require_evidence(self):
        medium = evaluate(self.profile, ["src/build.py"], "develop")
        high = evaluate(self.profile, [".github/workflows/solo.yml"], "develop")
        evidence = f"space accept {SHA}\nEvidence: Diff reviewed\nTests: CI run 14"
        self.assertEqual(lifecycle(medium, self.pr, [comment(evidence)], self.issue), ("done", []))
        self.assertEqual(lifecycle(high, self.pr, [comment(evidence)], self.issue)[0], "verification")
        evidence += "\nDesign: Issue 7\nRollback: Revert\nAI review: Summary in issue"
        self.assertEqual(lifecycle(high, self.pr, [comment(evidence)], self.issue), ("done", []))
        self.assertEqual(lifecycle(high, self.pr, [comment(evidence)],
                                   dict(self.issue, recorded=False))[0], "in-progress")
        self.assertEqual(lifecycle(medium, self.pr, [comment(evidence)],
                                   dict(self.issue, issue_exists=False))[0], "in-progress")
        reject = comment(f"space request-changes {SHA}", comment_id=2)
        self.assertEqual(lifecycle(high, self.pr, [comment(evidence), reject], self.issue)[0],
                         "in-progress")

    @patch("space_solo_gate.comments")
    @patch("space_solo_gate.github")
    def test_authorization_must_precede_pr_and_come_from_owner(self, api, discussion):
        api.return_value = {"number": 7}
        expired = comment("space authorize")
        expired["updated_at"] = OPENED
        discussion.return_value = [[expired, comment("space authorize", login="other")]]
        self.assertFalse(linked_issue("owner/project", self.pr, "Owner")["recorded"])
        discussion.return_value = [[comment("space authorize")]]
        self.assertTrue(linked_issue("owner/project", self.pr, "Owner")["recorded"])
