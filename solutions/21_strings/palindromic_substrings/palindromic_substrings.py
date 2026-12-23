# Approach: for each of the 2n-1 centers, expand outwards while the ends match; each successful step is one palindrome.
# Key insight: the palindromes at a center are nested, so their number equals the radius reached.
# Time: O(n^2)  Space: O(1)
# Brute force: test every substring for being a palindrome, O(n^3).
def countSubstrings(s: str) -> int:
    n = len(s)
    count = 0
    for c in range(2 * n - 1):
        l = c // 2
        r = l + c % 2
        while l >= 0 and r < n and s[l] == s[r]:
            count += 1
            l -= 1
            r += 1
    return count
