"""Pattern 8: topological sort. Worked problem: Course Schedule II."""

from collections import deque


def course_order(n, prerequisites):
    """Return an order for courses 0..n-1, or [] if there is a cycle.

    Each pair [course, prereq] means prereq must come first.
    """
    after = [[] for _ in range(n)]  # after[p]: courses that wait for p
    indegree = [0] * n              # prerequisites not yet taken
    for course, prereq in prerequisites:
        after[prereq].append(course)
        indegree[course] += 1
    ready = deque(c for c in range(n) if indegree[c] == 0)
    order = []
    while ready:
        c = ready.popleft()
        order.append(c)
        for nxt in after[c]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                ready.append(nxt)
    return order if len(order) == n else []
