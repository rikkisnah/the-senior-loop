"""Tests for the usage meter. Run with: python3 tests.py"""
import unittest

from clock import FakeClock
from meter import BucketMeter, UsageMeter
from ranking import top_keys


class ProvidedCodeTests(unittest.TestCase):
    def test_fake_clock_advances(self):
        clock = FakeClock()
        clock.advance(5)
        self.assertEqual(clock.now(), 5)

    def test_top_keys_orders_by_total(self):
        totals = {"a": 5, "b": 9, "c": 7}
        self.assertEqual(top_keys(totals, 2), ["b", "c"])

    def test_top_keys_leaves_out_zero(self):
        self.assertEqual(top_keys({"a": 0, "b": 3}, 5), ["b"])

    def test_top_keys_breaks_ties_by_smaller_key(self):
        totals = {"zed": 4, "amy": 4, "bob": 9}
        self.assertEqual(top_keys(totals, 3), ["bob", "amy", "zed"])


class MeterContract:
    """Stages 1 and 2. Both meters must pass these."""

    meter_class = None

    def setUp(self):
        self.clock = FakeClock()
        self.meter = self.meter_class(10, self.clock)

    def test_unknown_key_is_zero(self):
        self.assertEqual(self.meter.used("nobody"), 0)

    def test_record_then_used(self):
        self.meter.record("a", 100)
        self.clock.advance(3)
        self.meter.record("a", 50)
        self.assertEqual(self.meter.used("a"), 150)

    def test_event_exactly_window_old_is_out(self):
        self.meter.record("a", 100)
        self.clock.advance(9)
        self.assertEqual(self.meter.used("a"), 100)
        self.clock.advance(1)
        self.assertEqual(self.meter.used("a"), 0)

    def test_keys_are_separate(self):
        self.meter.record("a", 1)
        self.meter.record("b", 2)
        self.assertEqual(self.meter.used("a"), 1)
        self.assertEqual(self.meter.used("b"), 2)

    def test_top_counts_only_the_window(self):
        self.meter.record("old", 500)
        self.clock.advance(10)
        self.meter.record("b", 7)
        self.meter.record("a", 7)
        self.meter.record("c", 9)
        self.assertEqual(self.meter.top(2), ["c", "a"])
        self.assertEqual(self.meter.top(5), ["c", "a", "b"])

    def test_late_event_counts(self):
        self.clock.advance(20)
        self.assertTrue(self.meter.record_at("a", 30, 15))
        self.assertEqual(self.meter.used("a"), 30)

    def test_late_event_outside_window_is_dropped(self):
        self.clock.advance(20)
        self.assertFalse(self.meter.record_at("a", 30, 10))
        self.assertEqual(self.meter.used("a"), 0)

    def test_out_of_order_events_expire_in_time_order(self):
        self.clock.advance(10)
        self.meter.record_at("a", 5, 10)
        self.meter.record_at("a", 70, 3)
        self.assertEqual(self.meter.used("a"), 75)
        self.clock.advance(3)
        self.assertEqual(self.meter.used("a"), 5)

    def test_future_timestamp_is_an_error(self):
        with self.assertRaises(ValueError):
            self.meter.record_at("a", 1, 99)


class UsageMeterTests(MeterContract, unittest.TestCase):
    meter_class = UsageMeter


class BucketMeterTests(MeterContract, unittest.TestCase):
    """Stage 3."""

    meter_class = BucketMeter

    def test_memory_is_bounded_by_the_window(self):
        for _ in range(500):
            for _ in range(20):
                self.meter.record("hot", 1)
            self.clock.advance(1)
        self.assertLessEqual(self.meter.stored("hot"), 10)

    def test_idle_key_expires(self):
        self.meter.record("a", 40)
        self.clock.advance(25)
        self.assertEqual(self.meter.used("a"), 0)
        self.assertEqual(self.meter.stored("a"), 0)


if __name__ == "__main__":
    unittest.main()
