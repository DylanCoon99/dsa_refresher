# Approach: for each of the 2n-1 centers (a character or a gap), expand outwards while the two ends match; keep the best.
# Key insight: a palindrome is fixed by its center and radius, and a bigger palindrome contains a smaller one around the same center.
# Time: O(n^2)  Space: O(1)
# Brute force: test every substring for being a palindrome, O(n^3).
def longestPalindrome(s: str) -> str:
    n = len(s)
    best_start, best_len = 0, 0
    for c in range(2 * n - 1):
        l = c // 2
        r = l + c % 2
        while l >= 0 and r < n and s[l] == s[r]:
            l -= 1
            r += 1
        if r - l - 1 > best_len:
            best_len = r - l - 1
            best_start = l + 1
    return s[best_start:best_start + best_len]
