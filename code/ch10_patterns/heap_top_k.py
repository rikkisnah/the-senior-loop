"""Pattern 10: heap and top-k. Worked problem: Top K Frequent Elements."""

import heapq
from collections import Counter


def top_k_frequent(nums, k):
    """Return up to k values, most frequent first."""
    if k <= 0:
        return []
    counts = Counter(nums)
    heap = []                       # (count, value); smallest count on top
    for value, count in counts.items():
        if len(heap) < k:
            heapq.heappush(heap, (count, value))
        elif count > heap[0][0]:
            heapq.heapreplace(heap, (count, value))
    return [value for count, value in sorted(heap, reverse=True)]
