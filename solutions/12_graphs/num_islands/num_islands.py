# Approach: scan the grid; at each unvisited land cell count one island and flood-fill it with an
#           explicit stack, sinking cells as they are visited.
# Key insight: each island is discovered exactly once, at its first cell in scan order, because the
#              flood fill marks all of it.
# Time: O(rows * cols)  Space: O(rows * cols)
# Brute force: for each land cell, flood-fill its island with a fresh visited array and count the cell
#              only if it is the first cell of that island, O((rows * cols)^2).
def numIslands(grid: list[list[str]]) -> int:
    rows, cols = len(grid), len(grid[0])
    islands = 0
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] != "1":
                continue
            islands += 1
            grid[i][j] = "0"
            stack = [(i, j)]
            while stack:
                r, c = stack.pop()
                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                        grid[nr][nc] = "0"
                        stack.append((nr, nc))
    return islands
