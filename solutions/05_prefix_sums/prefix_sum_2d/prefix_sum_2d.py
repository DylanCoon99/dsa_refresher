# Approach: P[i][j] holds the sum of the top-left i x j block; a query is
#           P[r2+1][c2+1] - P[r1][c2+1] - P[r2+1][c1] + P[r1][c1].
# Key insight: a rectangle is a big corner rectangle minus two strips, plus the doubly-removed corner.
# Time: O(rows*cols) build, O(1) query  Space: O(rows*cols)
# Brute force: add up every cell of the query rectangle, O(rows*cols) per query.
class PrefixSum2D:
    def __init__(self, grid: list[list[int]]):
        rows, cols = len(grid), len(grid[0])
        self._p = [[0] * (cols + 1) for _ in range(rows + 1)]
        for i in range(rows):
            for j in range(cols):
                self._p[i + 1][j + 1] = grid[i][j] + self._p[i][j + 1] + self._p[i + 1][j] - self._p[i][j]

    def sumRegion(self, r1: int, c1: int, r2: int, c2: int) -> int:
        p = self._p
        return p[r2 + 1][c2 + 1] - p[r1][c2 + 1] - p[r2 + 1][c1] + p[r1][c1]
