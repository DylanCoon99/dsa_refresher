import heapq


# Approach: keep a max-heap of the k closest points so far (heapq is a min-heap, so store negated squared distance); evict the top when a closer point arrives.
# Key insight: the farthest of the current k candidates is the only one that can be replaced, and the max-heap exposes it.
# Time: O(n log k)  Space: O(k)
# Brute force: sort all points by squared distance and take the first k, O(n log n).
def kClosest(points: list[list[int]], k: int) -> list[list[int]]:
    heap: list[tuple[int, int]] = []  # (-squared distance, index)
    for i, (x, y) in enumerate(points):
        d = x * x + y * y
        if len(heap) < k:
            heapq.heappush(heap, (-d, i))
        elif d < -heap[0][0]:
            heapq.heapreplace(heap, (-d, i))
    return [points[i] for _, i in heap]
