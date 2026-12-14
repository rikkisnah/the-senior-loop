"""Each test shows the mistake, then the fix."""
import unittest

import pitfalls


class MutableDefaultTests(unittest.TestCase):
    def test_shared_default_remembers_earlier_calls(self):
        first = pitfalls.add_tag_shared("a")
        second = pitfalls.add_tag_shared("b")
        self.assertIs(first, second)
        self.assertEqual(second[-2:], ["a", "b"])

    def test_none_default_gives_a_fresh_list(self):
        self.assertEqual(pitfalls.add_tag("a"), ["a"])
        self.assertEqual(pitfalls.add_tag("b"), ["b"])


class ModifyWhileIteratingTests(unittest.TestCase):
    def test_in_place_removal_skips_a_neighbor(self):
        nodes = ["ok1", "bad1", "bad2", "ok2"]
        self.assertEqual(
            pitfalls.drop_failed_in_place(nodes), ["ok1", "bad2", "ok2"])

    def test_building_a_new_list_is_right(self):
        nodes = ["ok1", "bad1", "bad2", "ok2"]
        self.assertEqual(pitfalls.drop_failed(nodes), ["ok1", "ok2"])


class ShallowCopyTests(unittest.TestCase):
    def test_shared_rows_all_change(self):
        board = pitfalls.grid_shared(2, 3)
        board[0][0] = 7
        self.assertEqual(board, [[7, 0, 0], [7, 0, 0]])

    def test_separate_rows(self):
        board = pitfalls.grid(2, 3)
        board[0][0] = 7
        self.assertEqual(board, [[7, 0, 0], [0, 0, 0]])

    def test_slice_copy_shares_rows_and_deepcopy_does_not(self):
        board = pitfalls.grid(2, 2)
        shallow = board[:]
        deep = pitfalls.snapshot(board)
        board[1][1] = 9
        self.assertEqual(shallow[1][1], 9)
        self.assertEqual(deep[1][1], 0)


class DivisionTests(unittest.TestCase):
    def test_floor_and_true_division(self):
        self.assertEqual(7 / 2, 3.5)
        self.assertEqual(7 // 2, 3)
        self.assertEqual(-7 // 2, -4)
        self.assertEqual(-7 % 2, 1)
        self.assertIsInstance(6 / 2, float)

    def test_midpoint_is_an_int(self):
        self.assertEqual(pitfalls.midpoint(0, 7), 3)
        self.assertIsInstance(pitfalls.midpoint(0, 7), int)

    def test_truncate_div(self):
        self.assertEqual(pitfalls.truncate_div(-7, 2), -3)
        self.assertEqual(pitfalls.truncate_div(7, -2), -3)
        self.assertEqual(pitfalls.truncate_div(7, 2), 3)

    def test_float_division_loses_big_integers(self):
        big = 10 ** 17 + 1
        self.assertNotEqual(int(big / 1), big)
        self.assertEqual(big // 1, big)

    def test_pages_needed(self):
        self.assertEqual(pitfalls.pages_needed(10, 5), 2)
        self.assertEqual(pitfalls.pages_needed(11, 5), 3)
        self.assertEqual(pitfalls.pages_needed(0, 5), 0)


class SliceTests(unittest.TestCase):
    def test_last_zero_items(self):
        items = [1, 2, 3]
        self.assertEqual(pitfalls.last_k_wrong(items, 0), [1, 2, 3])
        self.assertEqual(pitfalls.last_k(items, 0), [])
        self.assertEqual(pitfalls.last_k(items, 2), [2, 3])

    def test_windows(self):
        self.assertEqual(
            pitfalls.windows([1, 2, 3, 4], 2), [[1, 2], [2, 3], [3, 4]])
        self.assertEqual(pitfalls.windows([1, 2], 3), [])

    def test_slice_ends_are_exclusive_and_forgiving(self):
        items = [10, 20, 30, 40]
        self.assertEqual(items[1:3], [20, 30])
        self.assertEqual(items[2:99], [30, 40])
        with self.assertRaises(IndexError):
            items[99]


class RecursionTests(unittest.TestCase):
    def test_deep_chain_breaks_recursion(self):
        chain = pitfalls.make_chain(100_000)
        with self.assertRaises(RecursionError):
            pitfalls.length_recursive(chain)
        self.assertEqual(pitfalls.length_iterative(chain), 100_000)


class HeapTests(unittest.TestCase):
    def test_min_heap_pops_smallest(self):
        self.assertEqual(pitfalls.top_two_wrong([5, 1, 9, 3]), [1, 3])
        self.assertEqual(pitfalls.top_two([5, 1, 9, 3]), [9, 5])


if __name__ == "__main__":
    unittest.main()
