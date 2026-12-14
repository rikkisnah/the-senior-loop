# Chapter 10: The patterns

Python 3, standard library only. Every listing in Chapter 10 is copied
from one of these files.

| File | Pattern | Functions |
|---|---|---|
| `hash_map.py` | Hash map lookup | `two_sum` |
| `two_pointers.py` | Two pointers | `three_sum` |
| `sliding_window.py` | Sliding window | `min_window` |
| `binary_search.py` | Binary search on an answer | `hours_needed`, `min_eating_speed` |
| `monotonic_stack.py` | Monotonic stack | `daily_temperatures` |
| `intervals.py` | Intervals | `merge_intervals` |
| `grid_bfs.py` | BFS on a grid | `oranges_rotting` |
| `topo_sort.py` | Topological sort | `course_order` |
| `union_find.py` | Union-find | `UnionFind`, `count_components` |
| `heap_top_k.py` | Heap and top-k | `top_k_frequent` |
| `backtracking.py` | Backtracking | `subsets` |
| `dynamic_programming.py` | Dynamic programming | `coin_change`, `count_ways` |
| `lru_cache.py` | Design a class | `LRUCache` |
| `test_patterns.py` | Tests for all of the above | |

## Run the tests

From the book's root folder:

```
python3 -m unittest discover -s code/ch10_patterns -v
```

Or from inside this folder:

```
python3 -m unittest -v
```
