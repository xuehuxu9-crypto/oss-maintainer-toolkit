import unittest

from oss_maintainer_toolkit.review import summarize_pr


class ReviewTests(unittest.TestCase):
    def test_pr_summary_detects_high_risk_security_change(self) -> None:
        result = summarize_pr("Update auth flow", changed_files=["src/auth/tokens.py"])
        self.assertEqual(result.risk, "High")
        self.assertIn("security", result.review_checklist[-1])
