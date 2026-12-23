# Approach: if the total is odd the answer is False; otherwise ask whether some subset sums to total / 2,
#           with reach[s] = "some subset of the numbers so far sums to s", sweeping s downward per number.
# Key insight: equal halves means one subset hits exactly half the total (0/1 knapsack with weight = value).
# Time: O(n * sum)  Space: O(sum)
# Brute force: enumerate all 2^n subsets.
def canPartition(nums: list[int]) -> bool:
    total = sum(nums)
    if total % 2:
        return False
    half = total // 2
    reach = [True] + [False] * half
    for x in nums:
        for s in range(half, x - 1, -1):
            if reach[s - x]:
                reach[s] = True
    return reach[half]
