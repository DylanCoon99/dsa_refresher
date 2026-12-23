# Approach: with P = sum of the "+" numbers, P - (total - P) = target, so P = (total + target) / 2; count
#           subsets summing to P with ways[s] swept downward per number (zeros then double the count).
# Key insight: a sign assignment is exactly a choice of which subset gets "+", so this is subset-sum counting.
# Time: O(n * sum)  Space: O(sum)
# Brute force: try all 2^n sign assignments.
def findTargetSumWays(nums: list[int], target: int) -> int:
    total = sum(nums)
    if abs(target) > total or (total + target) % 2:
        return 0
    want = (total + target) // 2
    ways = [1] + [0] * want
    for x in nums:
        for s in range(want, x - 1, -1):
            ways[s] += ways[s - x]  # for x = 0 this doubles every entry
    return ways[want]
