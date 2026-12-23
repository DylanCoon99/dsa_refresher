# Approach: ways[j] = number of ways the first j characters of t appear in the prefix of s seen so far; for
#           each character of s, sweep j downward and add ways[j - 1] where s's character equals t[j - 1].
# Key insight: a character of s can always be skipped (ways stay), or used as the last match of t[:j].
# Time: O(|s| * |t|)  Space: O(|t|)
# Brute force: recursion over (i, j) without a cache, exponential time.
def numDistinct(s: str, t: str) -> int:
    ways = [1] + [0] * len(t)  # the empty prefix of t appears exactly once
    for ch in s:
        for j in range(len(t), 0, -1):
            if t[j - 1] == ch:
                ways[j] += ways[j - 1]
    return ways[len(t)]
