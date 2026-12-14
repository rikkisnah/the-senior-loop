"""Tests for the fluency snippets. Run from the book's root with:

python3 -m unittest discover -s code/ch13_python_fluency -v
"""
import os
import tempfile
import unittest

import fluency
from fluency import Cell, Job


class CollectionsTests(unittest.TestCase):
    def test_top_words_breaks_ties_by_word(self):
        text = "the cat and the dog and the bird"
        self.assertEqual(
            fluency.top_words(text, 3),
            [("the", 3), ("and", 2), ("bird", 1)])

    def test_nodes_by_rack(self):
        pairs = [("r1", "a"), ("r2", "b"), ("r1", "c")]
        self.assertEqual(
            fluency.nodes_by_rack(pairs), {"r1": ["a", "c"], "r2": ["b"]})

    def test_last_lines(self):
        self.assertEqual(fluency.last_lines(range(10), 3), [7, 8, 9])
        self.assertEqual(fluency.last_lines([], 3), [])

    def test_bfs_order(self):
        graph = {"a": ["b", "c"], "b": ["d"], "c": ["d"]}
        self.assertEqual(fluency.bfs_order(graph, "a"), ["a", "b", "c", "d"])


class HeapTests(unittest.TestCase):
    def test_k_largest(self):
        self.assertEqual(fluency.k_largest([5, 1, 9, 3, 7], 2), [9, 7])

    def test_largest_first(self):
        self.assertEqual(fluency.largest_first([2, 9, 4]), [9, 4, 2])


class BisectTests(unittest.TestCase):
    def test_count_in_range(self):
        nums = [1, 3, 3, 5, 8, 13]
        self.assertEqual(fluency.count_in_range(nums, 3, 8), 4)
        self.assertEqual(fluency.count_in_range(nums, 9, 12), 0)

    def test_value_at(self):
        times, values = [10, 20, 30], ["a", "b", "c"]
        self.assertIsNone(fluency.value_at(times, values, 5))
        self.assertEqual(fluency.value_at(times, values, 20), "b")
        self.assertEqual(fluency.value_at(times, values, 99), "c")


class ItertoolsTests(unittest.TestCase):
    def test_pairs_with_sum(self):
        self.assertEqual(
            fluency.pairs_with_sum([4, 6, 5, 5], 10), [(0, 1), (2, 3)])

    def test_running_totals(self):
        self.assertEqual(fluency.running_totals([3, 1, 2]), [3, 4, 6])

    def test_runs(self):
        self.assertEqual(
            fluency.runs("aaabcc"), [("a", 3), ("b", 1), ("c", 2)])

    def test_neighbors(self):
        cells = fluency.neighbors(0, 0)
        self.assertEqual(len(cells), 8)
        self.assertNotIn((0, 0), cells)
        self.assertIn((-1, 1), cells)


class CacheTests(unittest.TestCase):
    def test_ways_to_climb(self):
        self.assertEqual(fluency.ways_to_climb(5), 8)
        self.assertEqual(fluency.ways_to_climb(90), 4660046610375530309)


class DataclassTests(unittest.TestCase):
    def test_jobs_come_out_by_priority_then_name(self):
        jobs = [Job(2, "train"), Job(1, "eval", gpus=8), Job(1, "burn")]
        self.assertEqual(fluency.run_order(jobs), ["burn", "eval", "train"])

    def test_gpus_take_no_part_in_equality(self):
        self.assertEqual(Job(1, "a", gpus=1), Job(1, "a", gpus=8))

    def test_frozen_cell_is_hashable(self):
        seen = {Cell(0, 1)}
        self.assertIn(Cell(0, 1), seen)


class SortingTests(unittest.TestCase):
    def test_rank_hosts(self):
        errors = {"n3": 4, "n1": 9, "n2": 4}
        self.assertEqual(fluency.rank_hosts(errors), ["n1", "n2", "n3"])

    def test_by_rack_then_name_desc(self):
        nodes = [("r2", "a"), ("r1", "b"), ("r1", "c"), ("r2", "d")]
        self.assertEqual(
            fluency.by_rack_then_name_desc(nodes),
            [("r1", "c"), ("r1", "b"), ("r2", "d"), ("r2", "a")])


class TextTests(unittest.TestCase):
    def test_parse_pairs(self):
        self.assertEqual(
            fluency.parse_pairs("host=a1 temp=71 note=x=y"),
            {"host": "a1", "temp": "71", "note": "x=y"})

    def test_parse_log_line(self):
        line = "12:00:01 ERROR gpu=3 fell off the bus\n"
        self.assertEqual(
            fluency.parse_log_line(line),
            ("12:00:01", "ERROR", 3, "fell off the bus"))
        self.assertIsNone(fluency.parse_log_line("garbage"))

    def test_join_report(self):
        self.assertEqual(fluency.join_report({"b": 2, "a": 1}), "a: 1\nb: 2")


class FileTests(unittest.TestCase):
    def test_count_levels_skips_bad_lines(self):
        lines = [
            '{"level": "INFO"}',
            '{"level": "ERROR"}',
            "",
            "not json",
            '{"msg": "no level"}',
            "[1, 2]",
            '{"level": "ERROR"}',
        ]
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "app.log")
            with open(path, "w") as handle:
                handle.write("\n".join(lines) + "\n")
            counts, bad = fluency.count_levels(path)
        self.assertEqual(counts, {"INFO": 1, "ERROR": 2})
        self.assertEqual(bad, 3)


if __name__ == "__main__":
    unittest.main()
