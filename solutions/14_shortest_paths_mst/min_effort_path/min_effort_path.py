import heapq


# Approach: Dijkstra on the grid where a path's cost is the largest step so far (max instead of sum); the first time the bottom-right cell is popped its cost is the answer.
# Key insight: max(cost so far, step) never decreases along a path, so the greedy finalization of Dijkstra still holds.
# Time: O(R * C * log(R * C))  Space: O(R * C)
# Brute force: DFS over every simple route, tracking the largest step, exponential in R * C.
def minimumEffortPath(heights: list[list[int]]) -> int:
    rows, cols = len(heights), len(heights[0])
    best = [[float("inf")] * cols for _ in range(rows)]
    best[0][0] = 0
    heap = [(0, 0, 0)]
    while heap:
        effort, r, c = heapq.heappop(heap)
        if effort > best[r][c]:
            continue
        if r == rows - 1 and c == cols - 1:
            return effort
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols:
                e = max(effort, abs(heights[nr][nc] - heights[r][c]))
                if e < best[nr][nc]:
                    best[nr][nc] = e
                    heapq.heappush(heap, (e, nr, nc))
    return 0
