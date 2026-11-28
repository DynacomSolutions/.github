"""Check that the no-hosted-runners required workflow stays a disabled stub.

Owner order, 28 Nov 2026: the guard costs nothing and passes. The job is skipped
(`if: false`), so no runner starts and the required check passes.
"""

import unittest
from pathlib import Path

WORKFLOW = Path(__file__).with_name("no-hosted-runners.yml")


class DisabledGuardTest(unittest.TestCase):
    def setUp(self):
        self.source = WORKFLOW.read_text()

    def test_job_is_skipped(self):
        self.assertIn("    if: false\n", self.source)

    def test_job_name_matches_required_check(self):
        self.assertIn("    name: No GitHub-hosted runners\n", self.source)

    def test_no_self_hosted_runner_or_steps_with_code(self):
        self.assertNotIn("k3s-guard", self.source.replace("#", "\n#").split("jobs:")[1])
        self.assertNotIn("uses:", self.source)


if __name__ == "__main__":
    unittest.main()
