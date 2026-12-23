# Approach: variable window with 26 counters; the window is valid while length - maxCount <= k, else shrink by one.
# Key insight: maxCount may be stale (never decreased) because the answer only grows when a new, truly larger count appears.
# Time: O(n)  Space: O(1)
# Brute force: for every substring count letters and test length - max <= k, O(n^2 * 26).
def characterReplacement(s: str, k: int) -> int:
    count = [0] * 26
    best = max_count = left = 0
    for right, ch in enumerate(s):
        idx = ord(ch) - ord("A")
        count[idx] += 1
        max_count = max(max_count, count[idx])
        if right - left + 1 - max_count > k:
            count[ord(s[left]) - ord("A")] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best
