# Approach: lcs(i, j) = LCS of a[:i] and b[:j]; equal last characters extend lcs(i - 1, j - 1) by one,
#           otherwise take the larger of dropping the last character of a or of b.
# Key insight: the answer for a pair of prefixes depends only on three smaller prefix pairs.
# Time: O(|a| * |b|)  Space: O(|a| * |b|) memo, O(|b|) tab (two rows)
# Brute force: try every subsequence of a and test it against b, O(2^|a| * |b|).
from functools import cache


def lcsMemo(a: str, b: str) -> int:
    @cache
    def lcs(i: int, j: int) -> int:
        if i == 0 or j == 0:
            return 0
        if a[i - 1] == b[j - 1]:
            return lcs(i - 1, j - 1) + 1
        return max(lcs(i - 1, j), lcs(i, j - 1))

    return lcs(len(a), len(b))


def lcsTab(a: str, b: str) -> int:
    prev = [0] * (len(b) + 1)
    for ca in a:
        cur = [0]
        for j, cb in enumerate(b, 1):
            cur.append(prev[j - 1] + 1 if ca == cb else max(prev[j], cur[j - 1]))
        prev = cur
    return prev[len(b)]
