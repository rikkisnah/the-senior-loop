"""Seven Python mistakes that cost rounds, each beside its fix."""
import copy
import heapq


# 1. Mutable default argument ----------------------------------------

def add_tag_shared(tag, tags=[]):
    """Wrong. The one default list is shared by every call."""
    tags.append(tag)
    return tags


def add_tag(tag, tags=None):
    if tags is None:
        tags = []
    tags.append(tag)
    return tags


# 2. Changing a list while iterating over it -------------------------

def drop_failed_in_place(nodes):
    """Wrong. Removing shifts the list and the loop skips an item."""
    for node in nodes:
        if node.startswith("bad"):
            nodes.remove(node)
    return nodes


def drop_failed(nodes):
    return [node for node in nodes if not node.startswith("bad")]


# 3. Shallow copies of nested lists ----------------------------------

def grid_shared(rows, cols):
    """Wrong. Every row is the same list object."""
    return [[0] * cols] * rows


def grid(rows, cols):
    return [[0] * cols for _ in range(rows)]


def snapshot(board):
    """board[:] copies the outer list only. This copies the rows too."""
    return copy.deepcopy(board)


# 4. Integer and float division --------------------------------------

def midpoint(lo, hi):
    """// gives an int. (lo + hi) / 2 gives a float and breaks a[mid]."""
    return (lo + hi) // 2


def truncate_div(a, b):
    """Divide and drop the fraction, as C and Java do. -7 by 2 is -3."""
    q = abs(a) // abs(b)
    return q if (a < 0) == (b < 0) else -q


def pages_needed(items, per_page):
    """Ceiling division in integers. No float, no math.ceil."""
    return (items + per_page - 1) // per_page


# 5. Off by one in slices --------------------------------------------

def last_k_wrong(items, k):
    """Wrong for k == 0: items[-0:] is the whole list."""
    return items[-k:]


def last_k(items, k):
    return items[len(items) - k:]


def windows(items, k):
    """Every run of k items. There are len(items) - k + 1 of them."""
    return [items[i:i + k] for i in range(len(items) - k + 1)]


# 6. Recursion depth -------------------------------------------------

def length_recursive(node):
    """Fails past about 1,000 nodes with RecursionError."""
    if node is None:
        return 0
    return 1 + length_recursive(node[1])


def length_iterative(node):
    count = 0
    while node is not None:
        count += 1
        node = node[1]
    return count


def make_chain(n):
    """A linked list of n nodes as nested (value, next) tuples."""
    node = None
    for value in range(n):
        node = (value, node)
    return node


# 7. heapq is a min-heap ---------------------------------------------

def top_two_wrong(nums):
    """Wrong. Pops the two smallest."""
    heap = list(nums)
    heapq.heapify(heap)
    return [heapq.heappop(heap), heapq.heappop(heap)]


def top_two(nums):
    heap = [-n for n in nums]
    heapq.heapify(heap)
    return [-heapq.heappop(heap), -heapq.heappop(heap)]
