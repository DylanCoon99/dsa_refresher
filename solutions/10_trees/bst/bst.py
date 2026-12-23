# Approach: unbalanced BST; walk down with a parent pointer, two-child erase copies the successor's key up and unlinks the successor.
# Key insight: the successor (leftmost node of the right subtree) has no left child, so removing it is the easy 0/1-child case.
# Time: O(h) per op (O(log n) expected on random keys)  Space: O(n)
# Brute force: keep a sorted list, O(n) per insert/erase.
class BST:
    class _Node:
        def __init__(self, key: int) -> None:
            self.key = key
            self.left: BST._Node | None = None
            self.right: BST._Node | None = None

    def __init__(self) -> None:
        self._root: BST._Node | None = None
        self._size = 0

    def insert(self, v: int) -> bool:
        if self._root is None:
            self._root = BST._Node(v)
            self._size += 1
            return True
        cur = self._root
        while True:
            if v == cur.key:
                return False
            if v < cur.key:
                if cur.left is None:
                    cur.left = BST._Node(v)
                    break
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = BST._Node(v)
                    break
                cur = cur.right
        self._size += 1
        return True

    def contains(self, v: int) -> bool:
        cur = self._root
        while cur is not None:
            if v == cur.key:
                return True
            cur = cur.left if v < cur.key else cur.right
        return False

    def erase(self, v: int) -> bool:
        parent: BST._Node | None = None
        cur = self._root
        while cur is not None and cur.key != v:
            parent = cur
            cur = cur.left if v < cur.key else cur.right
        if cur is None:
            return False
        if cur.left is not None and cur.right is not None:
            # Two children: copy the successor's key up, then remove the successor instead.
            sp, s = cur, cur.right
            while s.left is not None:
                sp, s = s, s.left
            cur.key = s.key
            parent, cur = sp, s
        child = cur.left if cur.left is not None else cur.right
        if parent is None:
            self._root = child
        elif parent.left is cur:
            parent.left = child
        else:
            parent.right = child
        self._size -= 1
        return True

    def inorder(self) -> list[int]:
        out: list[int] = []
        st: list[BST._Node] = []
        cur = self._root
        while cur is not None or st:
            while cur is not None:
                st.append(cur)
                cur = cur.left
            cur = st.pop()
            out.append(cur.key)
            cur = cur.right
        return out

    def size(self) -> int:
        return self._size
