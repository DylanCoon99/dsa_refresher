# Approach: count what t needs; expand right, tracking how many needed characters are still missing;
#           when none are, shrink from the left as far as possible, recording the shortest window.
# Key insight: keep a single "missing" counter so that checking whether the window covers t is O(1), not O(alphabet).
# Time: O(|s| + |t|)  Space: O(alphabet)
# Brute force: for every substring of s test whether it covers t, O(|s|^2 * (|s| + |t|)) or O(|s|^2) with incremental counts.
def minWindow(s: str, t: str) -> str:
    n = len(s)
    need: dict[str, int] = {}
    for ch in t:
        need[ch] = need.get(ch, 0) + 1
    missing = len(t)
    best_len, best_start, left = n + 1, 0, 0
    for right, ch in enumerate(s):
        # need[ch] > 0 means this occurrence is still useful to t.
        if need.get(ch, 0) > 0:
            missing -= 1
        need[ch] = need.get(ch, 0) - 1
        while missing == 0:
            if right - left + 1 < best_len:
                best_len = right - left + 1
                best_start = left
            need[s[left]] += 1
            if need[s[left]] > 0:
                missing += 1
            left += 1
    return "" if best_len > n else s[best_start : best_start + best_len]
