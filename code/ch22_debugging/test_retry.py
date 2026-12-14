"""Tests for the retry helper.

Runs against fixed/retry.py by default. To run the same tests
against the buggy version:

    RETRY_IMPL=buggy python3 -m unittest test_retry -v
"""
import importlib
import os
import unittest

IMPL = os.environ.get("RETRY_IMPL", "fixed")
retry = importlib.import_module(IMPL + ".retry")


class FlakyTask:
    """Fails `failures` times with `error`, then returns "ok"."""

    def __init__(self, failures, error=None):
        self.failures = failures
        self.error = error or retry.TransientError("busy")
        self.calls = 0

    def __call__(self):
        self.calls += 1
        if self.calls <= self.failures:
            raise self.error
        return "ok"


def make(sleeps, **kwargs):
    """A Retrier that records its sleeps and has full jitter."""
    return retry.Retrier(sleep=sleeps.append, rand=lambda: 1.0,
                         **kwargs)


class ShippedTests(unittest.TestCase):
    """The tests the module came with. They pass on both versions."""

    def test_returns_value_first_try(self):
        sleeps = []
        self.assertEqual(make(sleeps).call(FlakyTask(0)), "ok")
        self.assertEqual(sleeps, [])

    def test_retries_then_succeeds(self):
        sleeps = []
        retrier = make(sleeps)
        self.assertEqual(retrier.call(FlakyTask(2)), "ok")
        self.assertEqual(retrier.attempts_made, 3)

    def test_rejects_zero_attempts(self):
        with self.assertRaises(ValueError):
            retry.Retrier(max_attempts=0)

    def test_delay_is_capped(self):
        self.assertEqual(make([]).delay_for(10), 8.0)


class BugHuntTests(unittest.TestCase):
    """One failing test per bug, written before each fix."""

    def test_no_sleep_after_final_attempt(self):
        sleeps = []
        task = FlakyTask(99)
        with self.assertRaises(retry.TransientError):
            make(sleeps, max_attempts=3).call(task)
        self.assertEqual(task.calls, 3)
        self.assertEqual(len(sleeps), 2)

    def test_other_errors_are_not_retried(self):
        sleeps = []
        task = FlakyTask(99, error=KeyError("region"))
        with self.assertRaises(KeyError):
            make(sleeps).call(task)
        self.assertEqual(task.calls, 1)
        self.assertEqual(sleeps, [])

    def test_delays_double_from_base(self):
        sleeps = []
        self.assertEqual(make(sleeps).call(FlakyTask(3)), "ok")
        self.assertEqual(sleeps, [0.5, 1.0, 2.0])


if __name__ == "__main__":
    unittest.main()
