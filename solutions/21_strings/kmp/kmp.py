# Approach: pi[i] extends the border of pi[i-1] when the next character matches, otherwise falls back along
#           shorter borders (pi[k-1]); the matcher runs the same loop over the text with pattern as the table.
# Key insight: each fallback strictly shrinks the current border, and the border grows by at most 1 per character, so the total work is amortised O(n).
# Time: O(n + m)  Space: O(m)
# Brute force: try the pattern at every start index, O(n * m).
def prefixFunction(s: str) -> list[int]:
    pi = [0] * len(s)
    k = 0
    for i in range(1, len(s)):
        c = s[i]
        while k > 0 and c != s[k]:
            k = pi[k - 1]
        if c == s[k]:
            k += 1
        pi[i] = k
    return pi


def kmpSearch(text: str, pattern: str) -> list[int]:
    m = len(pattern)
    if m == 0 or m > len(text):
        return []
    pi = prefixFunction(pattern)
    out: list[int] = []
    k = 0
    for i, c in enumerate(text):
        while k > 0 and c != pattern[k]:
            k = pi[k - 1]
        if c == pattern[k]:
            k += 1
        if k == m:
            out.append(i + 1 - m)
            k = pi[k - 1]
    return out
