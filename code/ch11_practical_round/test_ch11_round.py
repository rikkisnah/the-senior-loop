"""Checks both forms of the Chapter 11 codebase.

The starter must fail the way the chapter says it does. The solution
must pass. Each form is run in its own process, in its own folder,
because both contain modules with the same names.
"""
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))


def run(folder, script):
    result = subprocess.run(
        [sys.executable, script],
        cwd=os.path.join(HERE, folder),
        capture_output=True,
        text=True,
    )
    return result.returncode, result.stderr


class StarterTests(unittest.TestCase):
    def test_starter_has_one_failure_and_twenty_errors(self):
        code, output = run("starter", "tests.py")
        self.assertNotEqual(code, 0)
        self.assertIn("Ran 24 tests", output)
        self.assertIn("FAILED (failures=1, errors=20)", output)

    def test_the_one_failure_is_the_tie_break(self):
        _, output = run("starter", "tests.py")
        self.assertIn(
            "FAIL: test_top_keys_breaks_ties_by_smaller_key", output)


def run_stage(stage, tests_module):
    """Run the solution's tests against one stage's meter.py."""
    stage_dir = os.path.join(HERE, "stages", stage)
    solution_dir = os.path.join(HERE, "solution")
    code = (
        "import sys, unittest\n"
        f"sys.path[:0] = [{stage_dir!r}, {solution_dir!r}]\n"
        f"import {tests_module}\n"
        f"unittest.main(module={tests_module})\n"
    )
    result = subprocess.run(
        [sys.executable, "-c", code], capture_output=True, text=True)
    return result.returncode, result.stderr


class StageSnapshotTests(unittest.TestCase):
    """The summaries the chapter shows after each stage."""

    def test_after_stage_1(self):
        _, output = run_stage("stage1", "tests")
        self.assertIn("FAILED (errors=15)", output)

    def test_after_stage_2(self):
        _, output = run_stage("stage2", "tests")
        self.assertIn("FAILED (errors=11)", output)

    def test_wrong_turn_passes_every_provided_test(self):
        code, output = run_stage("stage3_wrong_turn", "tests")
        self.assertEqual(code, 0, output)

    def test_wrong_turn_is_caught_by_the_slot_test(self):
        _, output = run_stage("stage3_wrong_turn", "my_tests")
        self.assertIn("FAIL: test_slot_is_reused_a_lap_later", output)
        self.assertIn("AssertionError: 0 != 5", output)


class SolutionTests(unittest.TestCase):
    def test_provided_tests_pass(self):
        code, output = run("solution", "tests.py")
        self.assertEqual(code, 0, output)
        self.assertIn("Ran 24 tests", output)

    def test_tests_added_in_the_round_pass(self):
        code, output = run("solution", "my_tests.py")
        self.assertEqual(code, 0, output)
        self.assertIn("Ran 3 tests", output)


if __name__ == "__main__":
    unittest.main()
