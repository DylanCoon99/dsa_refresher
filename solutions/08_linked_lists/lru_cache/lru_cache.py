# Approach: a dict maps key -> node of a doubly linked list ordered by recency (next of the sentinel = newest).
# Key insight: the dict finds the node and unlinking/relinking it is O(1) pointer surgery, so a "touch" is O(1).
# Time: O(1) per operation  Space: O(capacity)
# Brute force: scan a recency-ordered list on every operation, O(capacity) each.
class _Node:
    __slots__ = ("key", "val", "prev", "next")

    def __init__(self, key: int = 0, val: int = 0) -> None:
        self.key = key
        self.val = val
        self.prev: "_Node" = self
        self.next: "_Node" = self


class LRUCache:
    def __init__(self, capacity: int) -> None:
        self._capacity = capacity
        self._index: dict[int, _Node] = {}
        self._sentinel = _Node()  # circular: sentinel.next = newest, sentinel.prev = oldest

    def _unlink(self, n: _Node) -> None:
        n.prev.next = n.next
        n.next.prev = n.prev

    def _push_front(self, n: _Node) -> None:
        s = self._sentinel
        n.prev = s
        n.next = s.next
        s.next.prev = n
        s.next = n

    def get(self, key: int) -> int:
        n = self._index.get(key)
        if n is None:
            return -1
        self._unlink(n)
        self._push_front(n)
        return n.val

    def put(self, key: int, value: int) -> None:
        n = self._index.get(key)
        if n is not None:
            n.val = value
            self._unlink(n)
            self._push_front(n)
            return
        if len(self._index) == self._capacity:
            oldest = self._sentinel.prev
            self._unlink(oldest)
            del self._index[oldest.key]
        n = _Node(key, value)
        self._index[key] = n
        self._push_front(n)
