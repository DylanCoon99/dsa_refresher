# Approach: make events (time, +1 for start / -1 for end), sort so that at equal times ends (-1) come
#           first, then walk the events keeping a running count and its maximum.
# Key insight: with half-open intervals an end at time t frees its slot before a start at t needs one.
# Time: O(n log n)  Space: O(n)
# Brute force: for each start point count how many intervals contain it: O(n^2).
def maxOverlap(intervals: list[list[int]]) -> int:
    events = []
    for start, end in intervals:
        events.append((start, 1))
        events.append((end, -1))
    events.sort()  # (time, delta): -1 sorts before +1 at equal times
    cur = 0
    best = 0
    for _, delta in events:
        cur += delta
        best = max(best, cur)
    return best
