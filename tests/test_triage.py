import unittest

from oss_maintainer_toolkit.models import TriageLabel
from oss_maintainer_toolkit.triage import triage_issue


class TriageTests(unittest.TestCase):
    def test_triage_bug_report(self) -> None:
        result = triage_issue("The command crashes with a traceback after upgrade")
        self.assertEqual(result.label, TriageLabel.BUG)
        self.assertGreater(result.confidence, 0.4)

    def test_triage_security_report(self) -> None:
        result = triage_issue("Possible token leak and vulnerability in workflow logs")
        self.assertEqual(result.label, TriageLabel.SECURITY)
