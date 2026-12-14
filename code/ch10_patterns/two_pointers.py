"""Pattern 2: two pointers. Worked problem: 3Sum."""


def three_sum(nums):
    """Return every unique triple of values that sums to zero."""
    nums = sorted(nums)
    n = len(nums)
    out = []
    for i in range(n - 2):
        if nums[i] > 0:
            break                   # the smallest of the three is positive
        if i > 0 and nums[i] == nums[i - 1]:
            continue                # this value has already been pinned
        lo, hi = i + 1, n - 1
        while lo < hi:
            total = nums[i] + nums[lo] + nums[hi]
            if total < 0:
                lo += 1
            elif total > 0:
                hi -= 1
            else:
                out.append([nums[i], nums[lo], nums[hi]])
                lo += 1
                hi -= 1
                while lo < hi and nums[lo] == nums[lo - 1]:
                    lo += 1         # step past copies of the value used
    return out
