"""The percentile function as the assistant first suggested it.

Kept for the chapter. It has a bug: do not use it. The fixed version
is in latency.py and the test that tells them apart is in
test_latency.py.
"""


def percentile(values, p):
    """Return the p-th percentile of values."""
    if not values:
        raise ValueError("no values")
    ordered = sorted(values)
    index = int(len(ordered) * p / 100)
    return ordered[min(index, len(ordered) - 1)]
