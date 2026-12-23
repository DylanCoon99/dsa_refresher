# Approach: build the prefix function of needle, then scan haystack keeping the current match length; stop at the first full match.
# Key insight: on a mismatch the matched part of the text is also a prefix of the needle, so fall back to its longest border instead of re-reading text.
# Time: O(n + m)  Space: O(m)
# Brute force: try the needle at every start index, O(n * m).
def strStr(haystack: str, needle: str) -> int:
    m = len(needle)
    if m == 0:
        return 0
    if m > len(haystack):
        return -1
    pi = [0] * m
    k = 0
    for i in range(1, m):
        c = needle[i]
        while k > 0 and c != needle[k]:
            k = pi[k - 1]
        if c == needle[k]:
            k += 1
        pi[i] = k
    k = 0
    for i, c in enumerate(haystack):
        while k > 0 and c != needle[k]:
            k = pi[k - 1]
        if c == needle[k]:
            k += 1
        if k == m:
            return i + 1 - m
    return -1
