# Approach: scan once keeping the running sum; a dict counts how often each earlier prefix sum
#           occurred, and each position adds count[running - k] to the answer.
# Key insight: a subarray sums to k exactly when two prefix sums differ by k, so counting becomes a lookup.
# Time: O(n)  Space: O(n)
# Brute force: for every start, extend the end and keep a running sum, O(n^2).
def subarraySum(nums: list[int], k: int) -> int:
    seen: dict[int, int] = {0: 1}  # the empty prefix
    running = 0
    count = 0
    for x in nums:
        running += x
        count += seen.get(running - k, 0)
        seen[running] = seen.get(running, 0) + 1
    return count
