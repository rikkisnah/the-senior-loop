"""Pattern 9: union-find. Worked problem: count connected components."""


class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))    # every node starts as a leader
        self.size = [1] * n
        self.count = n                  # number of groups

    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:   # path compression
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        """Join the groups of a and b. Return False if already joined."""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra             # the smaller group joins the larger
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        self.count -= 1
        return True


def count_components(n, edges):
    """Return the number of connected components among nodes 0..n-1."""
    uf = UnionFind(n)
    for a, b in edges:
        uf.union(a, b)
    return uf.count
