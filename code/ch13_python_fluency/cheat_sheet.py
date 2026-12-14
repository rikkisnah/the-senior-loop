"""The one-liners from Appendix B, each checked by an assert.

Run with: python3 cheat_sheet.py   (silence means every line holds)
"""
import bisect
import heapq
import math
from collections import Counter, defaultdict, deque


def lists_and_slices():
    nums = [3, 1, 2]
    nums.append(4)                    # push on the end, O(1)
    assert nums.pop() == 4            # pop from the end, O(1)
    assert sorted(nums) == [1, 2, 3]  # new list; nums is unchanged
    assert nums.sort() is None        # in place, returns None
    assert nums[-1] == 3              # last item
    assert nums[::-1] == [3, 2, 1]    # reversed copy
    assert nums[1:3] == [2, 3]        # items 1 and 2
    assert max([], default=0) == 0    # no ValueError on empty
    a, b = 1, 2
    a, b = b, a                       # swap, no temp
    assert (a, b) == (2, 1)


def dicts_and_sets():
    count = {}
    for ch in "banana":
        count[ch] = count.get(ch, 0) + 1
    assert count == {"b": 1, "a": 3, "n": 2}
    assert Counter("banana").most_common(1) == [("a", 3)]
    graph = defaultdict(list)
    graph["u"].append("v")
    assert "x" not in graph           # `in` does not create the key
    seen = {(0, 1)}                   # tuples are hashable, lists are not
    assert (0, 1) in seen
    assert list({"b": 1, "a": 2}) == ["b", "a"]   # insertion order


def queues_and_heaps():
    q = deque([1, 2, 3])
    q.append(4)
    assert q.popleft() == 1           # O(1); list.pop(0) is O(n)
    heap = []
    heapq.heappush(heap, (2, "b"))
    heapq.heappush(heap, (1, "a"))
    assert heap[0] == (1, "a")        # peek at the smallest
    assert heapq.heappop(heap) == (1, "a")
    assert heapq.nsmallest(2, [5, 1, 4]) == [1, 4]
    assert heapq.nlargest(2, [5, 1, 4]) == [5, 4]


def searching_sorted_data():
    a = [1, 3, 3, 5]
    assert bisect.bisect_left(a, 3) == 1    # first place 3 could go
    assert bisect.bisect_right(a, 3) == 3   # last place 3 could go
    bisect.insort(a, 4)                     # O(n): it shifts items
    assert a == [1, 3, 3, 4, 5]


def loops():
    names, ages = ["a", "b"], [30, 40]
    assert list(enumerate(names)) == [(0, "a"), (1, "b")]
    assert list(zip(names, ages)) == [("a", 30), ("b", 40)]
    assert [x * x for x in range(5) if x % 2 == 0] == [0, 4, 16]
    assert list(range(3, -1, -1)) == [3, 2, 1, 0]
    assert list(reversed(range(3))) == [2, 1, 0]
    assert any(x > 3 for x in [1, 5]) and all(x > 0 for x in [1, 5])


def strings():
    s = "  GPU 3, temp=71  "
    assert s.strip() == "GPU 3, temp=71"
    assert s.split() == ["GPU", "3,", "temp=71"]
    assert "a,b,,c".split(",") == ["a", "b", "", "c"]
    assert "temp=71=x".split("=", 1) == ["temp", "71=x"]
    assert "-".join(["a", "b"]) == "a-b"
    assert "abc"[::-1] == "cba"
    assert (ord("a"), chr(97)) == (97, "a")
    assert "71".isdigit() and not "7.1".isdigit()
    assert "Abc".lower() == "abc" and "abc".startswith("ab")
    node, dist = "n1", 2.5
    assert f"{node=} {dist:.2f}" == "node='n1' 2.50"   # = shows the name
    assert f"{7:>3}|{'ab':<4}|{5:03d}" == "  7|ab  |005"


def numbers():
    assert 7 / 2 == 3.5 and 7 // 2 == 3
    assert -7 // 2 == -4 and -7 % 2 == 1
    assert divmod(7, 2) == (3, 1)
    assert (7 + 2 - 1) // 2 == 4            # ceiling of 7 / 2
    assert math.inf > 10 ** 100             # the "no answer yet" value
    assert float("inf") == math.inf
    assert 2 ** 100 > 0                     # ints do not overflow
    assert 0 <= 3 < 5                       # chained comparison
    assert round(2.5) == 2 and round(3.5) == 4   # ties go to even


def truthiness():
    assert not any([0, "", [], {}, None])   # all of these are false
    count = 0
    assert not count                        # a bug if 0 is a real value
    assert count is not None                # the test you meant


ALL = [lists_and_slices, dicts_and_sets, queues_and_heaps,
       searching_sorted_data, loops, strings, numbers, truthiness]

if __name__ == "__main__":
    for check in ALL:
        check()
