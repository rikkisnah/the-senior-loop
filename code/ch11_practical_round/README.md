# Chapter 11: the practical coding round

A small staged codebase, a token usage meter, in two forms.

| Folder | What it holds |
|---|---|
| `starter/` | The round as you would receive it: provided code with one seeded bug, stubs that raise `NotImplementedError`, the tests, and the problem statement in `starter/README.md`. |
| `solution/` | The finished code, the tests added during the round (`my_tests.py`) and the benchmark (`bench.py`). |
| `stages/` | `meter.py` as it stood after stage 1, after stage 2, and in the middle of stage 3 with the wrong turn left in. The chapter's listings and test summaries for those moments come from these. |

## Run it

```
cd starter  && python3 tests.py     # FAILED (failures=1, errors=20)
cd solution && python3 tests.py     # OK, 24 tests
cd solution && python3 my_tests.py  # OK, 3 tests
cd solution && python3 bench.py
```

From the book's root, this checks both forms at once:

```
python3 -m unittest discover -s code/ch11_practical_round -v
```

To practice, copy `starter/` somewhere else, set a 60-minute timer, and
do not open `solution/` until it rings.
