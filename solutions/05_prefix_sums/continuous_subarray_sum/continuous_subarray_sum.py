# Approach: track prefix sums mod k, storing the earliest prefix length where each remainder appeared;
#           a repeat at distance >= 2 means the block between them sums to a multiple of k.
# Key insight: equal remainders of two prefix sums mean the block between them is divisible by k.
# Time: O(n)  Space: O(min(n, k))
# Brute force: try every start/end with length >= 2 and a running sum, O(n^2).
def checkSubarraySum(nums: list[int], k: int) -> bool:
    first: dict[int, int] = {0: 0}  # remainder -> earliest prefix length having it (0: empty prefix)
    running = 0
    for i, x in enumerate(nums):
        running += x
        rem = running % k
        length = i + 1  # prefix length
        if rem not in first:
            first[rem] = length
        elif length - first[rem] >= 2:
            return True
    return False
