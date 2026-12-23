# Approach: binary-search how many elements i of the shorter list go in the left half; the other list
#           contributes (m+n+1)//2 - i. The split is right when each left max <= the other side's right min.
# Key insight: the median is defined by a partition, so search for the partition, not for the value.
# Time: O(log(min(m, n)))  Space: O(1)
# Brute force: merge both lists and take the middle, O(m + n).
from math import inf


def findMedianSortedArrays(nums1: list[int], nums2: list[int]) -> float:
    a, b = (nums1, nums2) if len(nums1) <= len(nums2) else (nums2, nums1)
    m, n = len(a), len(b)
    half = (m + n + 1) // 2
    lo, hi = 0, m
    while lo <= hi:
        i = lo + (hi - lo) // 2  # elements taken from a
        j = half - i  # elements taken from b
        a_left = a[i - 1] if i > 0 else -inf
        a_right = a[i] if i < m else inf
        b_left = b[j - 1] if j > 0 else -inf
        b_right = b[j] if j < n else inf
        if a_left > b_right:
            hi = i - 1
        elif b_left > a_right:
            lo = i + 1
        else:
            left_max = max(a_left, b_left)
            if (m + n) % 2 == 1:
                return float(left_max)
            return (left_max + min(a_right, b_right)) / 2
    return 0.0  # unreachable for valid input
