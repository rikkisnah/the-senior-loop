"""Token usage per API key over a sliding window. Your work goes here."""
from ranking import top_keys


def in_window(ts, now, window):
    """True if an event at `ts` is inside the window that ends at `now`.

    Inside means now - ts < window. An event exactly `window` seconds
    old is already out.
    """
    return now - ts < window


class UsageMeter:
    """Tokens used per key over the last `window` seconds.

    `clock` is any object with a now() method. Never call time.time()
    in this class: the tests drive a FakeClock by hand.
    """

    def __init__(self, window, clock):
        self.window = window
        self.clock = clock

    def record(self, key, tokens):
        """Stage 1. Record `tokens` used by `key` at clock.now()."""
        raise NotImplementedError

    def used(self, key):
        """Stage 1. Tokens used by `key` inside the current window."""
        raise NotImplementedError

    def top(self, k):
        """Stage 1. The k busiest keys right now. Use ranking.top_keys."""
        raise NotImplementedError

    def record_at(self, key, tokens, ts):
        """Stage 2. Record an event that happened at time `ts`.

        Events can arrive late and out of order. Return True if the
        event was stored. An event already outside the window is
        dropped: return False. A `ts` later than clock.now() is a
        caller bug: raise ValueError.
        """
        raise NotImplementedError

    def stored(self, key):
        """Stage 4. How many entries this meter holds for `key`."""
        raise NotImplementedError


class BucketMeter:
    """Stage 3. Same answers as UsageMeter for whole-second timestamps.

    Holds at most `window` entries per key, however many events arrive.
    `window` is a whole number of seconds.
    """

    def __init__(self, window, clock):
        self.window = window
        self.clock = clock

    def record(self, key, tokens):
        raise NotImplementedError

    def record_at(self, key, tokens, ts):
        raise NotImplementedError

    def used(self, key):
        raise NotImplementedError

    def top(self, k):
        raise NotImplementedError

    def stored(self, key):
        raise NotImplementedError
