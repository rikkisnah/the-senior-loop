"""Pattern 1: hash map lookup. Worked problem: Two Sum."""


def two_sum(nums, target):
    """Return indices (i, j), i < j, with nums[i] + nums[j] == target.

    Returns None when no pair exists.
    """
    seen = {}                       # value -> index where it was seen
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:
            return seen[need], i
        seen[x] = i
    return None
