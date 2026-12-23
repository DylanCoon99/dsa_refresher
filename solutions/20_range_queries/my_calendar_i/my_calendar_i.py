# Approach: keep the accepted bookings' starts in a sorted list (with their ends alongside); bisect finds
#           where a new [s, e) would go, and only the booking before and the one after can collide with it.
# Key insight: accepted bookings are disjoint and sorted, so only the two neighbours of s need checking.
# Time: O(log n) search per call, plus an O(n) list insert that is a fast memmove in practice  Space: O(n)
# Brute force: compare against every stored booking, O(n) per call.
from bisect import bisect_left


class MyCalendar:
    def __init__(self) -> None:
        self._starts: list[int] = []
        self._ends: list[int] = []  # _ends[k] is the end of the booking starting at _starts[k]

    def book(self, start: int, end: int) -> bool:
        k = bisect_left(self._starts, start)  # first booking with start' >= start
        if k < len(self._starts) and self._starts[k] < end:
            return False
        if k > 0 and self._ends[k - 1] > start:
            return False
        self._starts.insert(k, start)
        self._ends.insert(k, end)
        return True
