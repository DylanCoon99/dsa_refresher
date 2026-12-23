# Approach: binary search on the speed k in [1, max pile]; feasible(k) = total hours <= h is monotone in k.
# Key insight: "smallest k such that ..." over a monotone predicate is binary search on the answer.
# Time: O(n log(max pile))  Space: O(1)
# Brute force: try k = 1, 2, 3, ... and recompute the hours each time, O(max pile * n).
def minEatingSpeed(piles: list[int], h: int) -> int:
    lo, hi = 1, max(piles)
    while lo < hi:
        mid = lo + (hi - lo) // 2
        hours = sum((p + mid - 1) // mid for p in piles)
        if hours <= h:
            hi = mid
        else:
            lo = mid + 1
    return lo
