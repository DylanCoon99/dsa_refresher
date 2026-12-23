# Approach: compress values to ranks, sweep right to left, and use a Fenwick tree of counts to ask
#           "how many already-seen values have a smaller rank" before inserting the current one.
# Key insight: sweeping from the right turns "smaller elements after me" into a prefix count over what is already inserted.
# Time: O(n log n)  Space: O(n)
# Brute force: for each i, scan everything after it, O(n^2).
from bisect import bisect_left


def countSmaller(nums: list[int]) -> list[int]:
    n = len(nums)
    ranks = sorted(set(nums))
    m = len(ranks)
    tree = [0] * (m + 1)
    counts = [0] * n
    for i in range(n - 1, -1, -1):
        rank = bisect_left(ranks, nums[i])
        c = 0
        j = rank
        while j > 0:  # ranks 0..rank-1
            c += tree[j]
            j -= j & -j
        counts[i] = c
        j = rank + 1
        while j <= m:
            tree[j] += 1
            j += j & -j
    return counts
