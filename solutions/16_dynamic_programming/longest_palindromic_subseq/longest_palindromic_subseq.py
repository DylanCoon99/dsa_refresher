# Approach: lps[i][j] = longest palindromic subsequence of s[i..j]; equal ends wrap lps[i+1][j-1] with 2,
#           otherwise take the better of dropping either end. Filled with i from the right, j to the right.
# Key insight: a palindrome's outer pair either matches (shrink both sides) or one end is unused.
# Time: O(n^2)  Space: O(n) with a rolling row
# Brute force: test every one of the 2^n subsequences for being a palindrome.
def longestPalindromeSubseq(s: str) -> int:
    n = len(s)
    row = [0] * n  # row[j] = lps[i][j] for the current i; lps[i][i] = 1
    for i in range(n - 1, -1, -1):
        diag = 0  # lps[i+1][j-1], which row[j-1] held before it was overwritten
        row[i] = 1
        for j in range(i + 1, n):
            saved = row[j]  # lps[i+1][j]
            if s[i] == s[j]:
                row[j] = diag + 2
            else:
                row[j] = max(row[j], row[j - 1])  # drop s[i] / drop s[j]
            diag = saved
    return row[n - 1]
