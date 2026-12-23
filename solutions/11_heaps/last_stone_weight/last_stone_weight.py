import heapq


# Approach: keep the stones in a max-heap (heapq is a min-heap, so store negated weights); repeatedly pop the two heaviest and push back their difference if non-zero.
# Key insight: each round only touches the current maximum, which is exactly what a heap offers.
# Time: O(n log n)  Space: O(n)
# Brute force: re-sort the stones every round and take the last two, O(n^2 log n).
def lastStoneWeight(stones: list[int]) -> int:
    heap = [-s for s in stones]
    heapq.heapify(heap)
    while len(heap) > 1:
        y = -heapq.heappop(heap)
        x = -heapq.heappop(heap)
        if y != x:
            heapq.heappush(heap, -(y - x))
    return -heap[0] if heap else 0
