from typing import Callable


# Approach: grow the window by one character on the right; while the predicate rejects it, shrink
#           from the left. Record the window length after each step.
# Key insight: with a monotone predicate, an invalid window can never be fixed by growing it, so the
#              left end only ever moves forward and each character is added and removed once.
# Time: O(n * cost of is_valid)  Space: O(alphabet)
# Brute force: test every substring from scratch, O(n^2) windows each costing O(n) to count.
def longestValidWindow(s: str, is_valid: Callable[[dict[str, int], int], bool]) -> int:
    freq: dict[str, int] = {}
    best = left = 0
    for right, ch in enumerate(s):
        freq[ch] = freq.get(ch, 0) + 1
        while not is_valid(freq, right - left + 1):
            freq[s[left]] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best
