from collections import deque


# Approach: run two multi-source searches uphill from the ocean borders (top/left for the Pacific,
#           bottom/right for the Atlantic), moving to neighbors that are at least as high; cells
#           reached by both are the answer.
# Key insight: reverse the flow. Asking which cells an ocean can reach by climbing is one search per
#              ocean instead of one search per cell.
# Time: O(rows * cols)  Space: O(rows * cols)
# Brute force: from every cell run a separate downhill search to see which oceans it reaches,
#              O((rows * cols)^2).
def pacificAtlantic(heights: list[list[int]]) -> list[list[int]]:
    rows, cols = len(heights), len(heights[0])

    def reach(pacific: bool) -> list[list[bool]]:
        seen = [[False] * cols for _ in range(rows)]
        queue = deque()

        def add(r, c):
            if not seen[r][c]:
                seen[r][c] = True
                queue.append((r, c))

        for r in range(rows):
            add(r, 0 if pacific else cols - 1)
        for c in range(cols):
            add(0 if pacific else rows - 1, c)
        while queue:
            r, c = queue.popleft()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < rows and 0 <= nc < cols and heights[nr][nc] >= heights[r][c]:
                    add(nr, nc)
        return seen

    p, a = reach(True), reach(False)
    return [[r, c] for r in range(rows) for c in range(cols) if p[r][c] and a[r][c]]
