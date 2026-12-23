# Approach: sort by end; keep an interval if it starts at or after the end of the last kept one,
#           otherwise count it as removed.
# Key insight: among intervals competing for the same slot, the one that ends earliest leaves the most
#              room, and swapping it in for any other choice never reduces the kept count (exchange argument).
# Time: O(n log n)  Space: O(1) extra
# Brute force: sort by start and run an O(n^2) longest-compatible-chain DP (or try every subset: O(2^n)).
def eraseOverlapIntervals(intervals: list[list[int]]) -> int:
    removed = 0
    last_end = -1  # starts are >= 0, so -1 accepts the first interval
    for start, end in sorted(intervals, key=lambda iv: iv[1]):
        if start >= last_end:
            last_end = end
        else:
            removed += 1
    return removed
