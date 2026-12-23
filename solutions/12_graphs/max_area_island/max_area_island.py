# Approach: for every land cell, flood-fill its island with an explicit stack while counting the
#           cells, sinking each cell as it is visited; keep the maximum count.
# Key insight: sinking cells as you visit them is the visited set, so each cell is expanded once and
#              each island is measured once.
# Time: O(rows * cols)  Space: O(rows * cols)
# Brute force: measure each island from every one of its cells with a fresh visited array, O((rows * cols)^2).
def maxAreaOfIsland(grid: list[list[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    best = 0
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] != 1:
                continue
            area = 0
            grid[i][j] = 0
            stack = [(i, j)]
            while stack:
                r, c = stack.pop()
                area += 1
                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 0
                        stack.append((nr, nc))
            best = max(best, area)
    return best
