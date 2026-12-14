"""Ranking helper for usage reports. Provided code, with the bug fixed."""


def top_keys(totals, k):
    """Return the k keys with the highest totals, highest first.

    `totals` maps key -> tokens used. Keys with a total of zero are
    left out. When two keys have the same total, the smaller key comes
    first, so the report is the same on every run.
    """
    busy = [(key, total) for key, total in totals.items() if total > 0]
    busy.sort(key=lambda kv: (-kv[1], kv[0]))
    return [key for key, _ in busy[:k]]
