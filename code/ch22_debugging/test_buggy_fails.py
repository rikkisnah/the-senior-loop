"""Checks that the bug-hunt tests fail on buggy/retry.py.

Runs test_retry.py in a child process with RETRY_IMPL=buggy and
confirms that exactly the three bug-hunt tests fail, and that the
shipped tests still pass.
"""
import os
import re
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))


class BuggyVersionFails(unittest.TestCase):
    def test_three_bug_hunt_tests_fail_on_buggy(self):
        env = dict(os.environ, RETRY_IMPL="buggy")
        run = subprocess.run(
            [sys.executable, "-m", "unittest", "test_retry", "-v"],
            cwd=HERE, env=env, capture_output=True, text=True)
        failed = set(re.findall(r"^FAIL: (\w+)", run.stderr, re.M))
        self.assertEqual(failed, {
            "test_no_sleep_after_final_attempt",
            "test_other_errors_are_not_retried",
            "test_delays_double_from_base",
        })
        self.assertIn("Ran 7 tests", run.stderr)
        self.assertIn("FAILED (failures=3)", run.stderr)


if __name__ == "__main__":
    unittest.main()
