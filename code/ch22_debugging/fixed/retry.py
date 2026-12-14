"""Retry helper for calls to the inventory service.

Contract:
- Call the task. If it returns, return its value.
- Retry only on TransientError. Any other exception goes straight
  to the caller, with no wait.
- The wait before retry k (the first retry is k = 1) is
  min(max_delay, base_delay * 2 ** (k - 1)), multiplied by a
  jitter factor between 0.5 and 1.0.
- After max_attempts failures, raise the last TransientError.
  Do not wait after the final attempt.
"""
import random
import time


class TransientError(Exception):
    """The call failed in a way that may pass next time."""


class Retrier:
    def __init__(self, max_attempts=4, base_delay=0.5, max_delay=8.0,
                 sleep=time.sleep, rand=random.random):
        if max_attempts < 1:
            raise ValueError("max_attempts must be at least 1")
        self.max_attempts = max_attempts
        self.base_delay = base_delay
        self.max_delay = max_delay
        self.sleep = sleep
        self.rand = rand
        self.attempts_made = 0

    def delay_for(self, retry):
        """Seconds to wait before retry number `retry` (first is 1)."""
        ceiling = min(self.max_delay,
                      self.base_delay * 2 ** (retry - 1))
        return ceiling * (0.5 + self.rand() / 2)

    def call(self, task):
        for attempt in range(1, self.max_attempts + 1):
            self.attempts_made = attempt
            try:
                return task()
            except TransientError:
                if attempt == self.max_attempts:
                    raise
                self.sleep(self.delay_for(attempt))
