import unittest

from oss_maintainer_toolkit.release import draft_changelog


class ReleaseTests(unittest.TestCase):
    def test_changelog_groups_commits(self) -> None:
        output = draft_changelog(["feat: add triage command", "fix: handle empty issue body"])
        self.assertIn("## Added", output)
        self.assertIn("## Fixed", output)
