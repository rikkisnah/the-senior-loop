"""Tests for every solution shown in Chapter 10.

Run from the book's root folder:

    python3 -m unittest discover -s code/ch10_patterns -v
"""

import random
import unittest
from itertools import combinations

from backtracking import subsets
from binary_search import hours_needed, min_eating_speed
from dynamic_programming import coin_change, count_ways
from grid_bfs import oranges_rotting
from hash_map import two_sum
from heap_top_k import top_k_frequent
from intervals import merge_intervals
from lru_cache import LRUCache
from monotonic_stack import daily_temperatures
from sliding_window import min_window
from topo_sort import course_order
from two_pointers import three_sum
from union_find import UnionFind, count_components


class TwoSumTest(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(two_sum([3, 8, 1, 6, 5], 7), (2, 3))

    def test_duplicate_values_use_two_positions(self):
        self.assertEqual(two_sum([3, 3], 6), (0, 1))

    def test_one_element_is_not_used_twice(self):
        self.assertIsNone(two_sum([3, 4], 6))

    def test_negatives_and_zero(self):
        self.assertEqual(two_sum([-4, 0, 9, 4], 0), (0, 3))

    def test_no_pair_and_empty(self):
        self.assertIsNone(two_sum([1, 2, 3], 100))
        self.assertIsNone(two_sum([], 0))


class ThreeSumTest(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(three_sum([-1, 0, 1, 2, -1, -4]),
                         [[-1, -1, 2], [-1, 0, 1]])

    def test_all_zeros_gives_one_triple(self):
        self.assertEqual(three_sum([0, 0, 0, 0]), [[0, 0, 0]])

    def test_duplicates_at_both_ends(self):
        self.assertEqual(three_sum([-2, 0, 0, 2, 2]), [[-2, 0, 2]])

    def test_too_short_or_no_triple(self):
        self.assertEqual(three_sum([]), [])
        self.assertEqual(three_sum([0, 0]), [])
        self.assertEqual(three_sum([1, 2, 3]), [])

    def test_input_is_not_reordered(self):
        nums = [3, -1, -2]
        three_sum(nums)
        self.assertEqual(nums, [3, -1, -2])

    def test_against_brute_force(self):
        rng = random.Random(7)
        for _ in range(200):
            nums = [rng.randint(-5, 5) for _ in range(rng.randint(0, 9))]
            want = sorted({tuple(sorted(c)) for c in combinations(nums, 3)
                           if sum(c) == 0})
            got = sorted(tuple(t) for t in three_sum(nums))
            self.assertEqual(got, want, nums)


class MinWindowTest(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(min_window("ADOBECODEBANC", "ABC"), "BANC")

    def test_repeats_in_t_count(self):
        self.assertEqual(min_window("AABC", "AA"), "AA")
        self.assertEqual(min_window("ABAC", "AA"), "ABA")

    def test_no_window(self):
        self.assertEqual(min_window("A", "AA"), "")
        self.assertEqual(min_window("XYZ", "A"), "")

    def test_empty_inputs(self):
        self.assertEqual(min_window("", "A"), "")
        self.assertEqual(min_window("ABC", ""), "")

    def test_whole_string_and_single_char(self):
        self.assertEqual(min_window("ABC", "CBA"), "ABC")
        self.assertEqual(min_window("A", "A"), "A")

    def test_against_brute_force(self):
        rng = random.Random(11)
        for _ in range(300):
            s = "".join(rng.choice("ABC") for _ in range(rng.randint(0, 8)))
            t = "".join(rng.choice("ABC") for _ in range(rng.randint(1, 3)))
            got = min_window(s, t)
            self.assertEqual(len(got), self._shortest(s, t), (s, t))
            if got:
                self.assertIn(got, s)
                self.assertTrue(self._covers(got, t))

    @staticmethod
    def _covers(window, t):
        return all(window.count(ch) >= t.count(ch) for ch in set(t))

    def _shortest(self, s, t):
        sizes = [j - i for i in range(len(s))
                 for j in range(i + 1, len(s) + 1)
                 if self._covers(s[i:j], t)]
        return min(sizes, default=0)


class MinEatingSpeedTest(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(hours_needed([3, 6, 7, 11], 4), 8)
        self.assertEqual(hours_needed([3, 6, 7, 11], 3), 10)
        self.assertEqual(min_eating_speed([3, 6, 7, 11], 8), 4)

    def test_hours_equal_piles_needs_largest_pile(self):
        self.assertEqual(min_eating_speed([30, 11, 23, 4, 20], 5), 30)

    def test_plenty_of_time_gives_speed_one(self):
        self.assertEqual(min_eating_speed([3, 6, 7, 11], 1000), 1)

    def test_single_pile(self):
        self.assertEqual(min_eating_speed([10], 3), 4)

    def test_impossible_inputs_raise(self):
        with self.assertRaises(ValueError):
            min_eating_speed([1, 2, 3], 2)
        with self.assertRaises(ValueError):
            min_eating_speed([], 5)

    def test_against_linear_scan(self):
        rng = random.Random(3)
        for _ in range(200):
            piles = [rng.randint(1, 30) for _ in range(rng.randint(1, 6))]
            h = rng.randint(len(piles), 40)
            want = next(k for k in range(1, 31)
                        if hours_needed(piles, k) <= h)
            self.assertEqual(min_eating_speed(piles, h), want)


class DailyTemperaturesTest(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(
            daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]),
            [1, 1, 4, 2, 1, 1, 0, 0])

    def test_equal_is_not_warmer(self):
        self.assertEqual(daily_temperatures([70, 70, 71]), [2, 1, 0])
        self.assertEqual(daily_temperatures([70, 70, 70]), [0, 0, 0])

    def test_falling_and_rising(self):
        self.assertEqual(daily_temperatures([5, 4, 3, 2]), [0, 0, 0, 0])
        self.assertEqual(daily_temperatures([1, 2, 3, 4]), [1, 1, 1, 0])

    def test_empty_and_single(self):
        self.assertEqual(daily_temperatures([]), [])
        self.assertEqual(daily_temperatures([50]), [0])


class MergeIntervalsTest(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(
            merge_intervals([[8, 10], [1, 3], [15, 18], [2, 6]]),
            [[1, 6], [8, 10], [15, 18]])

    def test_contained_interval_keeps_longer_end(self):
        self.assertEqual(merge_intervals([[1, 10], [2, 3], [4, 5]]),
                         [[1, 10]])

    def test_touching_ends_merge(self):
        self.assertEqual(merge_intervals([[1, 3], [3, 5]]), [[1, 5]])

    def test_empty_and_single(self):
        self.assertEqual(merge_intervals([]), [])
        self.assertEqual(merge_intervals([[4, 7]]), [[4, 7]])

    def test_input_is_not_modified(self):
        intervals = [[2, 6], [1, 3]]
        merge_intervals(intervals)
        self.assertEqual(intervals, [[2, 6], [1, 3]])


class OrangesRottingTest(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(
            oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]), 4)

    def test_unreachable_orange(self):
        self.assertEqual(
            oranges_rotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]), -1)

    def test_no_fresh_oranges(self):
        self.assertEqual(oranges_rotting([[0, 2]]), 0)
        self.assertEqual(oranges_rotting([[0]]), 0)
        self.assertEqual(oranges_rotting([]), 0)

    def test_fresh_but_nothing_rotten(self):
        self.assertEqual(oranges_rotting([[1]]), -1)

    def test_two_sources_meet_in_the_middle(self):
        self.assertEqual(oranges_rotting([[2, 1, 1, 1, 2]]), 2)

    def test_edges_do_not_wrap(self):
        # With a careless -1 index, the left 2 would reach the right 1.
        self.assertEqual(oranges_rotting([[2, 0, 1]]), -1)

    def test_grid_is_not_modified(self):
        grid = [[2, 1], [1, 1]]
        oranges_rotting(grid)
        self.assertEqual(grid, [[2, 1], [1, 1]])


class CourseOrderTest(unittest.TestCase):
    def assert_valid(self, n, prerequisites):
        order = course_order(n, prerequisites)
        self.assertEqual(sorted(order), list(range(n)))
        position = {c: i for i, c in enumerate(order)}
        for course, prereq in prerequisites:
            self.assertLess(position[prereq], position[course])

    def test_worked_example(self):
        pairs = [[1, 0], [2, 0], [3, 1], [3, 2]]
        self.assertEqual(course_order(4, pairs), [0, 1, 2, 3])
        self.assert_valid(4, pairs)

    def test_cycle_returns_empty(self):
        self.assertEqual(course_order(2, [[1, 0], [0, 1]]), [])
        self.assertEqual(course_order(3, [[0, 1], [1, 2], [2, 1]]), [])

    def test_self_loop_is_a_cycle(self):
        self.assertEqual(course_order(1, [[0, 0]]), [])

    def test_courses_with_no_prerequisites_are_included(self):
        self.assertEqual(course_order(3, []), [0, 1, 2])
        self.assert_valid(5, [[4, 3]])

    def test_duplicate_pair(self):
        self.assert_valid(2, [[1, 0], [1, 0]])

    def test_zero_courses(self):
        self.assertEqual(course_order(0, []), [])


class UnionFindTest(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(count_components(5, [[0, 1], [1, 2], [3, 4]]), 2)

    def test_no_edges_and_no_nodes(self):
        self.assertEqual(count_components(4, []), 4)
        self.assertEqual(count_components(0, []), 0)

    def test_redundant_edge_does_not_change_count(self):
        self.assertEqual(count_components(3, [[0, 1], [1, 2], [0, 2]]), 1)

    def test_union_reports_whether_it_joined(self):
        uf = UnionFind(3)
        self.assertTrue(uf.union(0, 1))
        self.assertFalse(uf.union(1, 0))
        self.assertEqual(uf.find(0), uf.find(1))
        self.assertNotEqual(uf.find(0), uf.find(2))

    def test_long_chain_is_compressed(self):
        n = 100_000
        uf = UnionFind(n)
        for i in range(n - 1):
            uf.union(i, i + 1)
        root = uf.find(0)
        self.assertEqual(uf.count, 1)
        self.assertEqual(uf.size[root], n)
        self.assertEqual(uf.find(n - 1), root)
        self.assertEqual(uf.parent[n - 1], root)


class TopKFrequentTest(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(top_k_frequent([1, 1, 1, 2, 2, 3], 2), [1, 2])

    def test_k_larger_than_distinct_values(self):
        self.assertEqual(top_k_frequent([4, 4, 9], 5), [4, 9])

    def test_k_zero_and_empty_input(self):
        self.assertEqual(top_k_frequent([1, 2], 0), [])
        self.assertEqual(top_k_frequent([], 3), [])

    def test_strings(self):
        words = ["gpu", "nic", "gpu", "ssd", "gpu", "nic"]
        self.assertEqual(top_k_frequent(words, 2), ["gpu", "nic"])

    def test_counts_match_a_full_sort(self):
        rng = random.Random(5)
        for _ in range(200):
            nums = [rng.randint(0, 6) for _ in range(rng.randint(0, 30))]
            k = rng.randint(1, 4)
            got = top_k_frequent(nums, k)
            all_counts = sorted((nums.count(v) for v in set(nums)),
                                reverse=True)
            self.assertEqual([nums.count(v) for v in got], all_counts[:k])


class SubsetsTest(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(
            subsets([1, 2, 3]),
            [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]])

    def test_empty_input_has_one_subset(self):
        self.assertEqual(subsets([]), [[]])

    def test_count_doubles_with_each_item(self):
        for n in range(8):
            result = subsets(list(range(n)))
            self.assertEqual(len(result), 2 ** n)
            self.assertEqual(len({tuple(s) for s in result}), 2 ** n)

    def test_results_are_independent_lists(self):
        result = subsets([1, 2])
        result[0].append(99)
        self.assertEqual(result[1:], [[1], [1, 2], [2]])


class CoinChangeTest(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(coin_change([1, 3, 4], 6), 2)

    def test_greedy_would_be_wrong(self):
        self.assertEqual(coin_change([1, 5, 10, 25], 30), 2)
        self.assertEqual(coin_change([1, 2, 5], 11), 3)

    def test_impossible(self):
        self.assertEqual(coin_change([2], 3), -1)
        self.assertEqual(coin_change([], 5), -1)

    def test_amount_zero(self):
        self.assertEqual(coin_change([2], 0), 0)
        self.assertEqual(coin_change([], 0), 0)

    def test_coin_larger_than_amount_is_ignored(self):
        self.assertEqual(coin_change([7, 2], 4), 2)


class CountWaysTest(unittest.TestCase):
    def test_combinations_not_orderings(self):
        # 5, 2+2+1, 2+1+1+1, 1+1+1+1+1
        self.assertEqual(count_ways([1, 2, 5], 5), 4)

    def test_impossible_and_zero(self):
        self.assertEqual(count_ways([2], 3), 0)
        self.assertEqual(count_ways([2], 0), 1)
        self.assertEqual(count_ways([], 0), 1)

    def test_coin_order_does_not_change_the_count(self):
        self.assertEqual(count_ways([5, 2, 1], 11), count_ways([1, 2, 5], 11))


class LRUCacheTest(unittest.TestCase):
    def test_worked_example(self):
        cache = LRUCache(2)
        cache.put(1, 1)
        cache.put(2, 2)
        self.assertEqual(cache.get(1), 1)       # 1 is now the newest
        cache.put(3, 3)                         # evicts 2
        self.assertEqual(cache.get(2), -1)
        cache.put(4, 4)                         # evicts 1
        self.assertEqual(cache.get(1), -1)
        self.assertEqual(cache.get(3), 3)
        self.assertEqual(cache.get(4), 4)

    def test_put_on_existing_key_updates_and_does_not_evict(self):
        cache = LRUCache(2)
        cache.put(1, "a")
        cache.put(2, "b")
        cache.put(1, "c")                       # update, 1 is newest
        self.assertEqual(len(cache.map), 2)
        cache.put(3, "d")                       # evicts 2, not 1
        self.assertEqual(cache.get(1), "c")
        self.assertEqual(cache.get(2), -1)

    def test_map_never_exceeds_capacity(self):
        cache = LRUCache(3)
        for i in range(50):
            cache.put(i, i)
            self.assertLessEqual(len(cache.map), 3)
        self.assertEqual(sorted(cache.map), [47, 48, 49])

    def test_capacity_one(self):
        cache = LRUCache(1)
        cache.put("a", 1)
        cache.put("b", 2)
        self.assertEqual(cache.get("a"), -1)
        self.assertEqual(cache.get("b"), 2)

    def test_capacity_zero_stores_nothing(self):
        cache = LRUCache(0)
        cache.put("a", 1)
        self.assertEqual(cache.get("a"), -1)
        self.assertEqual(len(cache.map), 0)

    def test_missing_key(self):
        self.assertEqual(LRUCache(2).get("nope"), -1)


if __name__ == "__main__":
    unittest.main()
