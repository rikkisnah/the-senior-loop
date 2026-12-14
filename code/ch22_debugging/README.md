# Chapter 22: Debugging code you did not write

A small retry helper with three seeded bugs, and the same helper fixed.

- `buggy/retry.py`: the module as the bug hunt starts.
- `fixed/retry.py`: the module after the three fixes.
- `test_retry.py`: four tests the module shipped with, plus one failing
  test per bug. Runs against `fixed` unless `RETRY_IMPL=buggy` is set.
- `test_buggy_fails.py`: confirms that exactly the three bug-hunt tests
  fail on the buggy version.

Run everything from the repository root:

    python3 -m unittest discover -s code/ch22_debugging -v

Run the tests against the buggy version, from this folder:

    RETRY_IMPL=buggy python3 -m unittest test_retry -v
