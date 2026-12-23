# Approach: binary search on the length L; for a fixed L, roll a polynomial hash over all windows and look for a repeated hash,
#           confirming each hit by direct comparison.
# Key insight: if a length-L substring repeats, so does every shorter one, so "has a duplicate of length L" is monotone in L.
# Time: O(n log n) expected  Space: O(n)
# Brute force: compare every pair of start positions and measure the common length, O(n^2) or worse.
def longestDupSubstring(s: str) -> str:
    n = len(s)
    mod = (1 << 61) - 1
    base = 0x9E3779B97F4A7C15 % mod
    h = [0] * (n + 1)
    pw = [1] * (n + 1)
    for i, c in enumerate(s):
        h[i + 1] = (h[i] * base + ord(c) + 1) % mod
        pw[i + 1] = pw[i] * base % mod

    def find(length: int) -> int:  # start of a repeated window of this length, or -1
        p = pw[length]
        seen: dict[int, list[int]] = {}
        for i in range(n - length + 1):
            v = (h[i + length] - h[i] * p) % mod
            bucket = seen.setdefault(v, [])
            for j in bucket:
                if s[j:j + length] == s[i:i + length]:
                    return i
            bucket.append(i)
        return -1

    lo, hi = 1, n - 1
    best_start, best_len = -1, 0
    while lo <= hi:
        mid = (lo + hi) // 2
        st = find(mid)
        if st >= 0:
            best_start, best_len = st, mid
            lo = mid + 1
        else:
            hi = mid - 1
    return "" if best_start < 0 else s[best_start:best_start + best_len]
