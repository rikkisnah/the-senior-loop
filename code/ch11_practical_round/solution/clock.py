"""Clocks. Plumbing: you should not need to change this file."""
import time


class RealClock:
    def now(self):
        return time.monotonic()


class FakeClock:
    """A clock for tests. Time moves only when you call advance()."""

    def __init__(self, start=0):
        self._now = start

    def now(self):
        return self._now

    def advance(self, seconds):
        self._now += seconds
