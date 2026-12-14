"""Tests added during the round. Run with: python3 my_tests.py"""
import random
import unittest

from clock import FakeClock
from meter import BucketMeter, UsageMeter


class SlotReuseTests(unittest.TestCase):
    def test_slot_is_reused_a_lap_later(self):
        clock = FakeClock()
        meter = BucketMeter(10, clock)
        meter.record("a", 100)       # second 0, slot 0
        clock.advance(10)
        meter.record("a", 5)         # second 10, slot 0 again
        self.assertEqual(meter.used("a"), 5)


class StoredTests(unittest.TestCase):
    def test_usage_meter_stores_one_entry_per_event(self):
        clock = FakeClock()
        meter = UsageMeter(10, clock)
        for _ in range(50):
            meter.record("a", 1)
        self.assertEqual(meter.stored("a"), 50)
        self.assertEqual(meter.stored("nobody"), 0)


class CrossCheckTests(unittest.TestCase):
    def test_both_meters_agree_on_random_traffic(self):
        rng = random.Random(7)
        for _ in range(200):
            clock = FakeClock()
            window = rng.randint(1, 8)
            exact = UsageMeter(window, clock)
            buckets = BucketMeter(window, clock)
            for _ in range(60):
                clock.advance(rng.randint(0, 3))
                key = rng.choice("abc")
                tokens = rng.randint(1, 9)
                ts = clock.now() - rng.randint(0, window + 2)
                self.assertEqual(
                    exact.record_at(key, tokens, ts),
                    buckets.record_at(key, tokens, ts))
                for k in "abc":
                    self.assertEqual(exact.used(k), buckets.used(k))
                self.assertEqual(exact.top(2), buckets.top(2))


if __name__ == "__main__":
    unittest.main()
