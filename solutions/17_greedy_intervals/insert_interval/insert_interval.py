# Approach: copy intervals that end before the new one starts; absorb every interval that starts at or
#           before the new end by widening the new interval; then copy the rest.
# Key insight: sortedness splits the list into before / overlapping / after, so one linear pass suffices.
# Time: O(n)  Space: O(n)
# Brute force: append the new interval and run a full sort-and-merge: O(n log n) (correct, but ignores sortedness).
def insert(intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
    out = []
    i = 0
    n = len(intervals)
    start, end = newInterval
    while i < n and intervals[i][1] < start:
        out.append(intervals[i])
        i += 1
    while i < n and intervals[i][0] <= end:
        start = min(start, intervals[i][0])
        end = max(end, intervals[i][1])
        i += 1
    out.append([start, end])
    out.extend(intervals[i:])
    return out
