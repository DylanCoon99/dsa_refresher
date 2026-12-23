# Approach: DP on earlier answers: ans[i] = ans[i >> 1] + (i & 1).
# Key insight: i is i/2 with one extra low bit, and i/2 < i has already been counted.
# Time: O(n)  Space: O(n) for the output
# Brute force: count the bits of every number separately, O(n log n).
def countBits(n: int) -> list[int]:
    ans = [0] * (n + 1)
    for i in range(1, n + 1):
        ans[i] = ans[i >> 1] + (i & 1)
    return ans
