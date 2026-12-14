# Appendix B: Python cheat sheet

Read this the night before. Do not learn anything new from it; wake the memory up. Chapter 13, Python under the clock, explains each item. Every code line below is an `assert` from `code/ch13_python_fluency/cheat_sheet.py`, so it has been run.

## Which structure

| Need | Use | Cost |
|---|---|---|
| Lookup by key, membership | `dict`, `set` | O(1) average |
| Ordered, index by position | `list` | O(1) index, append |
| Add and remove at both ends | `collections.deque` | O(1) each end |
| Smallest first | `heapq` on a list | O(log n) push, pop |
| Sorted, then search | `bisect` on a sorted list | O(log n) find |
| Count things | `collections.Counter` | O(n) to build |
| Group things | `defaultdict(list)` | O(1) per item |

## What each operation costs

| Operation | Cost |
|---|---|
| `x in list`, `list.index(x)` | O(n). Use a set. |
| `x in set`, `d[k]`, `d.get(k)` | O(1) average |
| `list.append`, `list.pop()` | O(1) |
| `list.pop(0)`, `list.insert(0, x)` | O(n). Use a deque. |
| `sorted(a)`, `a.sort()` | O(n log n), stable |
| `heappush`, `heappop` | O(log n) |
| `heapify(a)` | O(n) |
| `nlargest(k, a)`, `nsmallest(k, a)` | O(n log k) |
| `bisect_left`, `bisect_right` | O(log n) |
| `insort(a, x)` | O(n), it shifts items |
| `min`, `max`, `sum`, `len(set(a))` | O(n) |
| `a[i:j]` | O(j - i), it copies |
| `s += piece` in a loop | O(n squared) in total. Use `join`. |

## Lists and slices

```python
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
```

## Dicts, sets and counting

```python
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
```

## Queues and heaps

```python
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
```

For a max-heap, push `-x` and negate on the way out. In a tuple, put the priority first.

## Searching sorted data

```python
a = [1, 3, 3, 5]
assert bisect.bisect_left(a, 3) == 1    # first place 3 could go
assert bisect.bisect_right(a, 3) == 3   # last place 3 could go
bisect.insort(a, 4)                     # O(n): it shifts items
assert a == [1, 3, 3, 4, 5]
```

| Question | Expression |
|---|---|
| How many values are below `x`? | `bisect_left(a, x)` |
| How many are at or below `x`? | `bisect_right(a, x)` |
| How many are in `lo` to `hi`? | `bisect_right(a, hi) - bisect_left(a, lo)` |
| Latest entry at or before `t`? | index `bisect_right(times, t) - 1` |

## Loops

```python
names, ages = ["a", "b"], [30, 40]
assert list(enumerate(names)) == [(0, "a"), (1, "b")]
assert list(zip(names, ages)) == [("a", 30), ("b", 40)]
assert [x * x for x in range(5) if x % 2 == 0] == [0, 4, 16]
assert list(range(3, -1, -1)) == [3, 2, 1, 0]
assert list(reversed(range(3))) == [2, 1, 0]
assert any(x > 3 for x in [1, 5]) and all(x > 0 for x in [1, 5])
```

## Sorting

| Want | Write |
|---|---|
| Highest count, then name A to Z | `sorted(d, key=lambda k: (-d[k], k))` |
| By the second field | `sorted(rows, key=lambda r: r[1])` |
| Largest first | `sorted(a, reverse=True)` |
| Two keys, one a string Z to A | Sort by the minor key, then by the major key |
| Objects in a heap | `@dataclass(order=True)` |

## Strings

```python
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
```

## Numbers

```python
assert 7 / 2 == 3.5 and 7 // 2 == 3
assert -7 // 2 == -4 and -7 % 2 == 1
assert divmod(7, 2) == (3, 1)
assert (7 + 2 - 1) // 2 == 4            # ceiling of 7 / 2
assert math.inf > 10 ** 100             # the "no answer yet" value
assert float("inf") == math.inf
assert 2 ** 100 > 0                     # ints do not overflow
assert 0 <= 3 < 5                       # chained comparison
assert round(2.5) == 2 and round(3.5) == 4   # ties go to even
```

## itertools and functools

| Call | Gives |
|---|---|
| `combinations(a, 2)` | Every pair, no repeats, in order |
| `permutations(a)` | Every ordering |
| `product(a, b)` | Every `(x, y)` across two iterables |
| `accumulate(a)` | Running totals |
| `groupby(a)` | Runs of adjacent equal items. Sort first. |
| `islice(it, n)` | The first `n` of any iterator |
| `@lru_cache(maxsize=None)` | Memoizes a pure function of hashable arguments |

## Files, JSON and tests

| Task | Write |
|---|---|
| Read line by line | `with open(path) as f:` then `for line in f:` |
| Parse a JSON line | `json.loads(line)`; bad input raises `ValueError` |
| Write JSON | `json.dump(obj, f)` or `json.dumps(obj)` |
| Read a CSV | `csv.reader(f)`; do not `split(",")` |
| Run all tests | `python3 -m unittest discover -v` |
| Run one class | `python3 -m unittest test_mod.ClassName` |
| Run by name | `python3 -m unittest -k word` |
| Expect an error | `with self.assertRaises(ValueError):` |

## The mistakes, in one table

| Mistake | Write this |
|---|---|
| `def f(x, acc=[])` | `acc=None`, then create it inside |
| `[[0] * n] * m` | `[[0] * n for _ in range(m)]` |
| `b = a[:]` on nested lists | `copy.deepcopy(a)` |
| Removing from a list in its own loop | Build a new list |
| `a[(lo + hi) / 2]` | `(lo + hi) // 2` |
| `int(a / b)` to round up or down | `a // b`, or `(a + b - 1) // b` |
| `items[-k:]` when `k` can be 0 | `items[len(items) - k:]` |
| `range(len(a) - k)` for windows | `range(len(a) - k + 1)` |
| Recursion on deep input | A loop or an explicit stack |
| `heappush(h, x)` for largest first | `heappush(h, -x)` |
| `nums = nums.sort()` | `nums.sort()` or `nums = sorted(nums)` |
| `if not count` when 0 is valid | `if count is None` |
| `x is 5`, `s is "a"` | `==`; keep `is` for `None` |
| A list as a dict key | A tuple |
| Assigning an outer variable in a closure | Declare it `nonlocal` |
| `max(a)` on an empty list | `max(a, default=0)` |

```python
assert not any([0, "", [], {}, None])   # all of these are false
count = 0
assert not count                        # a bug if 0 is a real value
assert count is not None                # the test you meant
```

## Remember

- **Say the cost.** Name the cost of each built-in as you call it.
- **Say the tie-break.** Put it in the sort key before anyone asks.
- **Decide on bad input first.** Say what a bad line does before you write the parsing loop.
- **Ask how deep.** Know the depth of the input before you write a recursion.
