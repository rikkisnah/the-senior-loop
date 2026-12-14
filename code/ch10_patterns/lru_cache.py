"""Design a class: LRU cache with a hash map and a doubly linked list."""


class Node:
    def __init__(self, key=None, val=None):
        self.key, self.val = key, val
        self.prev = self.next = None


class LRUCache:
    def __init__(self, capacity):
        self.cap = capacity
        self.map = {}                           # key -> list node
        self.head, self.tail = Node(), Node()   # dummies: oldest, newest
        self.head.next, self.tail.prev = self.tail, self.head

    def _remove(self, node):
        node.prev.next, node.next.prev = node.next, node.prev

    def _add_newest(self, node):
        last = self.tail.prev
        last.next, node.prev = node, last
        node.next, self.tail.prev = self.tail, node

    def get(self, key):
        if key not in self.map:
            return -1
        node = self.map[key]
        self._remove(node)
        self._add_newest(node)                  # a read is a use
        return node.val

    def put(self, key, value):
        if key in self.map:
            self._remove(self.map[key])
        node = Node(key, value)
        self.map[key] = node
        self._add_newest(node)
        if len(self.map) > self.cap:
            oldest = self.head.next
            self._remove(oldest)
            del self.map[oldest.key]            # keep the map in step
