"""Pattern 3: sliding window. Worked problem: Minimum Window Substring."""

from collections import Counter


def min_window(s, t):
    """Return the shortest substring of s that holds every char of t.

    Repeats in t count. Returns "" when no window qualifies.
    """
    if not t or len(t) > len(s):
        return ""
    need = Counter(t)               # how many more of each char we lack
    missing = len(need)             # distinct chars that are still short
    best_lo, best_len = 0, len(s) + 1
    lo = 0
    for hi, ch in enumerate(s):
        if ch in need:
            need[ch] -= 1
            if need[ch] == 0:
                missing -= 1
        while missing == 0:         # valid: record it, then shrink
            if hi - lo + 1 < best_len:
                best_lo, best_len = lo, hi - lo + 1
            left = s[lo]
            if left in need:
                need[left] += 1
                if need[left] == 1:
                    missing += 1
            lo += 1
    if best_len > len(s):
        return ""
    return s[best_lo:best_lo + best_len]
