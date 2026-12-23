# Approach: keep the current values plus a Fenwick tree over them; update adds (val - old).
# Key insight: an assignment is an addition of the difference, and a range sum is two prefix sums.
# Time: O(n) build, O(log n) per call  Space: O(n)
# Brute force: loop over the range per query, O(n); or keep prefix sums and rebuild them per update, O(n).
class NumArray:
    def __init__(self, nums: list[int]) -> None:
        self._vals = list(nums)
        n = len(nums)
        tree = [0] * (n + 1)
        for i in range(1, n + 1):  # linear-time build: push each cell into its parent
            tree[i] += nums[i - 1]
            parent = i + (i & -i)
            if parent <= n:
                tree[parent] += tree[i]
        self._tree = tree

    def update(self, index: int, val: int) -> None:
        delta = val - self._vals[index]
        self._vals[index] = val
        tree = self._tree
        j = index + 1
        while j < len(tree):
            tree[j] += delta
            j += j & -j

    def sumRange(self, left: int, right: int) -> int:
        return self._prefix(right + 1) - self._prefix(left)

    def _prefix(self, count: int) -> int:
        tree = self._tree
        s = 0
        j = count
        while j > 0:
            s += tree[j]
            j -= j & -j
        return s
