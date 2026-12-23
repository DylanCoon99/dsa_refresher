# Approach: sort by right end; shoot at the first balloon's right end; every balloon whose start is
#           <= that position is burst too; the first one that starts after it needs a new arrow.
# Key insight: shooting at the earliest right end bursts the most balloons among those that must be
#              burst by the first arrow, and moving the arrow left would only lose some (exchange argument).
# Time: O(n log n)  Space: O(1) extra
# Brute force: try every subset of candidate positions (the right ends): O(2^n).
def findMinArrowShots(points: list[list[int]]) -> int:
    if not points:
        return 0
    arrows = 1
    pos = None
    for start, end in sorted(points, key=lambda p: p[1]):
        if pos is None:
            pos = end
        elif start > pos:
            arrows += 1
            pos = end
    return arrows
