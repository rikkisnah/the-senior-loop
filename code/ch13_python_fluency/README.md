# Chapter 13: Python under the clock

| File | What it holds |
|---|---|
| `fluency.py` | Short functions that each show one standard-library move: `Counter`, `defaultdict`, `deque`, `heapq`, `bisect`, `itertools`, `lru_cache`, `dataclass`, sort keys, text parsing, files and JSON. |
| `pitfalls.py` | Seven mistakes that cost rounds, each beside its fix. |
| `cheat_sheet.py` | The one-liners printed in Appendix B, each as an `assert`. |
| `test_cheat_sheet.py` | Runs every block of `cheat_sheet.py`. |
| `test_fluency.py` | Tests for `fluency.py`. |
| `test_pitfalls.py` | Tests that show each mistake happening, then the fix. |

Run from the book's root:

```
python3 -m unittest discover -s code/ch13_python_fluency -v
```

Run one class or one method from inside this folder:

```
python3 -m unittest test_pitfalls.DivisionTests
python3 -m unittest test_pitfalls.DivisionTests.test_truncate_div
python3 -m unittest -k windows
```

Appendix B uses the same two modules.
