# Approach: best(i) = max(best(i - 1), best(i - 2) + nums[i]); keep the last two values.
# Key insight: for each house you either skip it (keep the previous best) or take it (add it to the best two houses back).
# Time: O(n)  Space: O(1)
# Brute force: try every subset of houses with no two neighbours, O(2^n) time.
def rob(nums: list[int]) -> int:
    skip, take = 0, 0  # best for the houses before the previous one / up to the previous one
    for x in nums:
        skip, take = take, max(take, skip + x)
    return take
