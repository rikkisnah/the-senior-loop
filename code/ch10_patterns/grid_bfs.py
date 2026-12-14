"""Pattern 7: BFS on a grid. Worked problem: Rotting Oranges."""

from collections import deque


def oranges_rotting(grid):
    """Return the minutes until no fresh orange is left, or -1.

    Cells: 0 empty, 1 fresh, 2 rotten. The grid is not modified.
    """
    fresh = set()                   # cells still fresh
    queue = deque()                 # cells that rotted in the last minute
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell == 1:
                fresh.add((r, c))
            elif cell == 2:
                queue.append((r, c))
    minutes = 0
    while queue and fresh:
        for _ in range(len(queue)):             # one round is one minute
            r, c = queue.popleft()
            for cell in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if cell in fresh:
                    fresh.remove(cell)          # mark when queued
                    queue.append(cell)
        minutes += 1
    return -1 if fresh else minutes
