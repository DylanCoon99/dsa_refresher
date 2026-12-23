# Approach: cell j (1-indexed) holds the sum of the (j & -j) positions ending at j;
#           prefix queries walk j -= j & -j, updates walk j += j & -j.
# Key insight: the lowest set bit of an index is the size of the block it owns, so both walks take O(log n) steps.
# Time: O(log n) per call  Space: O(n)
# Brute force: a plain list with O(n) range sums (or O(n) prefix rebuild on each add).
class FenwickTree:
    def __init__(self, n: int) -> None:
        self._tree = [0] * (n + 1)

    def add(self, i: int, delta: int) -> None:
        tree = self._tree
        j = i + 1
        while j < len(tree):
            tree[j] += delta
            j += j & -j

    def prefixSum(self, i: int) -> int:
        tree = self._tree
        s = 0
        j = i + 1
        while j > 0:
            s += tree[j]
            j -= j & -j
        return s

    def rangeSum(self, l: int, r: int) -> int:
        return self.prefixSum(r) - self.prefixSum(l - 1)
