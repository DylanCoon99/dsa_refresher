# Approach: bottom-up array tree of size 2n: leaves at [n, 2n), node i = tree[2i] + tree[2i+1].
#           Updates rewrite the leaf and walk to the root; queries peel off whole blocks from both ends.
# Key insight: every node's sum is derived from its two children, so a point change touches one root-to-leaf path.
# Time: O(n) build, O(log n) per call  Space: O(n)
# Brute force: scan the list on every query, O(n) per query.
class SegmentTree:
    def __init__(self, values: list[int]) -> None:
        n = len(values)
        self._n = n
        tree = [0] * n + list(values)
        for i in range(n - 1, 0, -1):
            tree[i] = tree[2 * i] + tree[2 * i + 1]
        self._tree = tree

    def update(self, i: int, value: int) -> None:
        tree = self._tree
        p = i + self._n
        tree[p] = value
        p //= 2
        while p >= 1:
            tree[p] = tree[2 * p] + tree[2 * p + 1]
            p //= 2

    def query(self, l: int, r: int) -> int:
        tree = self._tree
        s = 0
        lo = l + self._n
        hi = r + self._n + 1
        while lo < hi:
            if lo & 1:
                s += tree[lo]
                lo += 1
            if hi & 1:
                hi -= 1
                s += tree[hi]
            lo //= 2
            hi //= 2
        return s
