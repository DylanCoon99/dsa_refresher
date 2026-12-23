# Approach: keep the window [left, right]; store each character's most recent index and, when the
#           new character was last seen inside the window, move left just past that index.
# Key insight: left only moves forward (use max), otherwise a stale index from before the window pulls it back.
# Time: O(n)  Space: O(alphabet)
# Brute force: check every substring for duplicates, O(n^2) substrings times O(n) to check (or O(n^2) with early exit).
def lengthOfLongestSubstring(s: str) -> int:
    last: dict[str, int] = {}
    best = left = 0
    for right, ch in enumerate(s):
        left = max(left, last.get(ch, -1) + 1)
        last[ch] = right
        best = max(best, right - left + 1)
    return best
