"""Pattern 11: backtracking. Worked problem: Subsets."""


def subsets(nums):
    """Return every subset of a list of distinct values."""
    out = []
    path = []

    def walk(start):
        out.append(path[:])         # record a copy of the path
        for i in range(start, len(nums)):
            path.append(nums[i])    # choose
            walk(i + 1)             # explore
            path.pop()              # undo

    walk(0)
    return out
