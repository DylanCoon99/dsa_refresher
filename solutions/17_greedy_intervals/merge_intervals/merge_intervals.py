# Approach: sort by start, then sweep once, extending the interval being built while the next start is
#           <= its end (closed intervals: touching merges), otherwise emit it and start a new one.
# Key insight: after sorting by start, an interval can only overlap the one being built, so a single
#              pass suffices.
# Time: O(n log n)  Space: O(n) for the output
# Brute force: repeatedly merge any overlapping pair until nothing changes: O(n^2) or worse.
def merge(intervals: list[list[int]]) -> list[list[int]]:
    out = []
    for start, end in sorted(intervals):
        if out and start <= out[-1][1]:
            out[-1][1] = max(out[-1][1], end)
        else:
            out.append([start, end])
    return out
