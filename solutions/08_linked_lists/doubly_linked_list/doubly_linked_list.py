# Approach: a circular list with one sentinel node; sentinel.next is the front, sentinel.prev the back.
# Key insight: with a sentinel every real node has non-null prev/next, so insert-before and unlink need no end cases.
# Time: O(1) per operation except remove/toList O(n)  Space: O(n)
# Brute force: a singly linked list with head/tail special cases (popBack is O(n)).
class Node:
    def __init__(self, val: int = 0) -> None:
        self.val = val
        self.prev: "Node" = self
        self.next: "Node" = self


class DoublyLinkedList:
    def __init__(self) -> None:
        self._sentinel = Node()
        self._size = 0

    def pushFront(self, v: int) -> None:
        self._insert_before(self._sentinel.next, v)

    def pushBack(self, v: int) -> None:
        self._insert_before(self._sentinel, v)

    def popFront(self) -> int:
        self._require_non_empty()
        return self._unlink(self._sentinel.next)

    def popBack(self) -> int:
        self._require_non_empty()
        return self._unlink(self._sentinel.prev)

    def front(self) -> int:
        self._require_non_empty()
        return self._sentinel.next.val

    def back(self) -> int:
        self._require_non_empty()
        return self._sentinel.prev.val

    def remove(self, v: int) -> bool:
        p = self._sentinel.next
        while p is not self._sentinel:
            if p.val == v:
                self._unlink(p)
                return True
            p = p.next
        return False

    def size(self) -> int:
        return self._size

    def empty(self) -> bool:
        return self._size == 0

    def toList(self) -> list[int]:
        out = []
        p = self._sentinel.next
        while p is not self._sentinel:
            out.append(p.val)
            p = p.next
        return out

    def _require_non_empty(self) -> None:
        if self._size == 0:
            raise IndexError("empty list")

    def _insert_before(self, pos: Node, v: int) -> None:
        n = Node(v)
        n.prev, n.next = pos.prev, pos
        pos.prev.next = n
        pos.prev = n
        self._size += 1

    def _unlink(self, n: Node) -> int:
        n.prev.next = n.next
        n.next.prev = n.prev
        self._size -= 1
        return n.val
