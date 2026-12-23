# Approach: tails[k] = smallest possible last value of a strictly increasing subsequence of length k + 1;
#           for each x, binary-search the first tail >= x and replace it (or append when x is larger than all).
# Key insight: tails stays sorted, so each element is placed with one binary search; strictness comes from
#              searching for the first tail >= x (bisect_left).
# Time: O(n log n)  Space: O(n)
# Brute force: len[i] = 1 + max len[j] over j < i with nums[j] < nums[i], O(n^2) time.
from bisect import bisect_left


def lengthOfLIS(nums: list[int]) -> int:
    tails: list[int] = []
    for x in nums:
        k = bisect_left(tails, x)
        if k == len(tails):
            tails.append(x)
        else:
            tails[k] = x
    return len(tails)
