# Approach: ways(i) = ways(i - 1) + ways(i - 2), since the last move was 1 or 2 steps; keep only two values.
# Key insight: the answer for step i only reads the previous two answers, so the table collapses to two variables.
# Time: O(n)  Space: O(1)
# Brute force: plain recursion on the last move, O(2^n) time.
def climbStairs(n: int) -> int:
    prev, cur = 1, 1  # ways(0), ways(1)
    for _ in range(2, n + 1):
        prev, cur = cur, prev + cur
    return cur
