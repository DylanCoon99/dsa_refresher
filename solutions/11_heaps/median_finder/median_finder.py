import heapq


# Approach: keep the smaller half in a max-heap (negated values in heapq) and the larger half in a min-heap, with the max-heap holding the extra element when the count is odd.
# Key insight: the median only depends on the two elements at the boundary between the halves, and each heap exposes exactly its boundary element.
# Time: O(log n) addNum, O(1) findMedian  Space: O(n)
# Brute force: keep a list and sort it (or insert in order) on every query, O(n log n) per findMedian.
class MedianFinder:
    def __init__(self) -> None:
        self._lo: list[int] = []  # smaller half, stored negated (max-heap)
        self._hi: list[int] = []  # larger half (min-heap)

    def addNum(self, num: int) -> None:
        if not self._lo or num <= -self._lo[0]:
            heapq.heappush(self._lo, -num)
        else:
            heapq.heappush(self._hi, num)
        if len(self._lo) > len(self._hi) + 1:
            heapq.heappush(self._hi, -heapq.heappop(self._lo))
        elif len(self._hi) > len(self._lo):
            heapq.heappush(self._lo, -heapq.heappop(self._hi))

    def findMedian(self) -> float:
        if len(self._lo) > len(self._hi):
            return float(-self._lo[0])
        return (-self._lo[0] + self._hi[0]) / 2.0
