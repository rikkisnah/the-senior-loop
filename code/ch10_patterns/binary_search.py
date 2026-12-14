"""Pattern 4: binary search on an answer. Worked problem: Koko."""


def hours_needed(piles, speed):
    """Hours to finish every pile at this speed, one pile per hour."""
    return sum((pile + speed - 1) // speed for pile in piles)


def min_eating_speed(piles, h):
    """Return the smallest speed that finishes all piles within h hours."""
    if not piles or h < len(piles):
        raise ValueError("no speed can finish these piles in time")
    lo, hi = 1, max(piles)          # the answer is always in [lo, hi]
    while lo < hi:
        mid = (lo + hi) // 2
        if hours_needed(piles, mid) <= h:
            hi = mid                # mid works, so the answer is <= mid
        else:
            lo = mid + 1            # mid fails, so the answer is > mid
    return lo
