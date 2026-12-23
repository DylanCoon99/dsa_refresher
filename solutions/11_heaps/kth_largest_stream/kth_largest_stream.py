import heapq


# Approach: keep a min-heap holding only the k largest values seen; its top is the k-th largest.
# Key insight: anything smaller than the current k-th largest can never become the answer again, so drop it.
# Time: O(log k) per add  Space: O(k)
# Brute force: append to a list and sort on every add, O(n log n) per call.
class KthLargest:
    def __init__(self, k: int, nums: list[int]) -> None:
        self._k = k
        self._heap: list[int] = []
        for v in nums:
            self.add(v)

    def add(self, val: int) -> int:
        if len(self._heap) < self._k:
            heapq.heappush(self._heap, val)
        elif val > self._heap[0]:
            heapq.heapreplace(self._heap, val)
        return self._heap[0]
