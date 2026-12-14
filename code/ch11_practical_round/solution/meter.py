"""Token usage per API key over a sliding window. Finished version."""
import heapq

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
        self._events = {}   # key -> min-heap of (ts, tokens)
        self._totals = {}   # key -> sum of the tokens in that heap

    def _evict(self, key, now):
        events = self._events.get(key)
        if events is None:
            return
        while events and not in_window(events[0][0], now, self.window):
            _, tokens = heapq.heappop(events)
            self._totals[key] -= tokens
        if not events:
            del self._events[key]
            del self._totals[key]

    def record(self, key, tokens):
        """Stage 1. Record `tokens` used by `key` at clock.now()."""
        self.record_at(key, tokens, self.clock.now())

    def used(self, key):
        """Stage 1. Tokens used by `key` inside the current window."""
        self._evict(key, self.clock.now())
        return self._totals.get(key, 0)

    def top(self, k):
        """Stage 1. The k busiest keys right now. Use ranking.top_keys."""
        totals = {key: self.used(key) for key in list(self._events)}
        return top_keys(totals, k)

    def record_at(self, key, tokens, ts):
        """Stage 2. Record an event that happened at time `ts`.

        Events can arrive late and out of order. Return True if the
        event was stored. An event already outside the window is
        dropped: return False. A `ts` later than clock.now() is a
        caller bug: raise ValueError.
        """
        now = self.clock.now()
        if ts > now:
            raise ValueError(f"timestamp {ts} is after now {now}")
        if not in_window(ts, now, self.window):
            return False
        heapq.heappush(self._events.setdefault(key, []), (ts, tokens))
        self._totals[key] = self._totals.get(key, 0) + tokens
        return True

    def stored(self, key):
        """Stage 4. How many entries this meter holds for `key`."""
        return len(self._events.get(key, ()))


class BucketMeter:
    """Stage 3. Same answers as UsageMeter for whole-second timestamps.

    Holds at most `window` entries per key, however many events arrive.
    `window` is a whole number of seconds.
    """

    def __init__(self, window, clock):
        self.window = window
        self.clock = clock
        self._slots = {}    # key -> {second % window: [second, tokens]}

    def record(self, key, tokens):
        self.record_at(key, tokens, self.clock.now())

    def record_at(self, key, tokens, ts):
        now = self.clock.now()
        if ts > now:
            raise ValueError(f"timestamp {ts} is after now {now}")
        if not in_window(ts, now, self.window):
            return False
        second = int(ts)
        slots = self._slots.setdefault(key, {})
        slot = slots.get(second % self.window)
        if slot is None or slot[0] != second:
            slots[second % self.window] = [second, tokens]
        else:
            slot[1] += tokens
        return True

    def used(self, key):
        now = self.clock.now()
        slots = self._slots.get(key)
        if slots is None:
            return 0
        for index in list(slots):
            if not in_window(slots[index][0], now, self.window):
                del slots[index]
        if not slots:
            del self._slots[key]
            return 0
        return sum(tokens for _, tokens in slots.values())

    def top(self, k):
        totals = {key: self.used(key) for key in list(self._slots)}
        return top_keys(totals, k)

    def stored(self, key):
        return len(self._slots.get(key, ()))
