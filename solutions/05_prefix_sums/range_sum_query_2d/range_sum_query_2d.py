# Approach: P[i][j] is the sum of the top-left i x j block; a query is
#           P[r2+1][c2+1] - P[r1][c2+1] - P[r2+1][c1] + P[r1][c1].
# Key insight: a rectangle is a corner block minus two strips, plus the corner subtracted twice.
# Time: O(rows*cols) build, O(1) query  Space: O(rows*cols)
# Brute force: add up every cell of the query rectangle, O(rows*cols) per query.
class NumMatrix:
    def __init__(self, matrix: list[list[int]]):
        rows, cols = len(matrix), len(matrix[0])
        self._p = [[0] * (cols + 1) for _ in range(rows + 1)]
        for i in range(rows):
            for j in range(cols):
                self._p[i + 1][j + 1] = matrix[i][j] + self._p[i][j + 1] + self._p[i + 1][j] - self._p[i][j]

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        p = self._p
        return p[row2 + 1][col2 + 1] - p[row1][col2 + 1] - p[row2 + 1][col1] + p[row1][col1]
