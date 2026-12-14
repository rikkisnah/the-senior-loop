"""Tests for Chapter 12. Run from the book's root with:

python3 -m unittest discover -s code/ch12_ai_assisted -v
"""
import unittest

import latency
import latency_suggested


class AssistantsOwnTest(unittest.TestCase):
    """The one test the assistant offered. Both versions pass it."""

    def test_median_of_five(self):
        values = [10, 20, 30, 40, 50]
        self.assertEqual(latency_suggested.percentile(values, 50), 30)
        self.assertEqual(latency.percentile(values, 50), 30)


class HandExampleTest(unittest.TestCase):
    """The example from the contract. It tells the versions apart."""

    values = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    def test_kept_version_matches_the_hand_example(self):
        self.assertEqual(latency.percentile(self.values, 90), 9)
        self.assertEqual(latency.percentile(self.values, 50), 5)

    def test_suggested_version_is_one_rank_high(self):
        self.assertEqual(latency_suggested.percentile(self.values, 90), 10)
        self.assertEqual(latency_suggested.percentile(self.values, 50), 6)


class PercentileEdgeTests(unittest.TestCase):
    def test_one_value(self):
        self.assertEqual(latency.percentile([42], 95), 42)

    def test_p100_is_the_maximum(self):
        self.assertEqual(latency.percentile([3, 1, 2], 100), 3)

    def test_input_is_not_reordered(self):
        values = [3, 1, 2]
        latency.percentile(values, 50)
        self.assertEqual(values, [3, 1, 2])

    def test_empty_raises(self):
        with self.assertRaises(ValueError):
            latency.percentile([], 95)

    def test_twenty_values(self):
        self.assertEqual(latency.percentile(list(range(1, 21)), 95), 19)


class ReadLatencyTests(unittest.TestCase):
    def test_good_line(self):
        line = '{"host": "a1", "latency_ms": 12.5}'
        self.assertEqual(latency.read_latency(line), ("a1", 12.5))

    def test_bad_lines(self):
        bad = [
            "not json",
            "[1, 2, 3]",
            '{"latency_ms": 5}',
            '{"host": "a1"}',
            '{"host": "a1", "latency_ms": "fast"}',
            '{"host": "a1", "latency_ms": true}',
            '{"host": "a1", "latency_ms": -1}',
            '{"host": 7, "latency_ms": 5}',
        ]
        for line in bad:
            with self.subTest(line=line):
                self.assertIsNone(latency.read_latency(line))


class P95ByHostTests(unittest.TestCase):
    def test_two_hosts_and_two_bad_lines(self):
        lines = ['{"host": "a1", "latency_ms": %d}' % n
                 for n in range(1, 21)]
        lines += [
            '{"host": "b2", "latency_ms": 7}',
            "",
            "oops",
            '{"host": "b2", "latency_ms": true}',
        ]
        result, skipped = latency.p95_by_host(lines)
        self.assertEqual(result, {"a1": 19, "b2": 7})
        self.assertEqual(skipped, 2)


if __name__ == "__main__":
    unittest.main()
