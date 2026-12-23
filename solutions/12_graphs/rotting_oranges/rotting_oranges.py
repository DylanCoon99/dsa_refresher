from collections import deque


# Approach: multi-source BFS. Start with every rotten orange in the queue, process the queue one level
#           (minute) at a time, rot fresh neighbors, and count the fresh oranges left.
# Key insight: oranges rot simultaneously, so seeding the queue with all rotten cells at once makes
#              BFS depth equal elapsed minutes.
# Time: O(rows * cols)  Space: O(rows * cols)
# Brute force: for each fresh orange run its own BFS to the nearest rotten orange and take the maximum,
#              O((rows * cols)^2).
def orangesRotting(grid: list[list[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    queue = deque()
    fresh = 0
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == 2:
                queue.append((i, j))
            elif grid[i][j] == 1:
                fresh += 1
    minutes = 0
    while queue and fresh > 0:
        minutes += 1
        for _ in range(len(queue)):
            r, c = queue.popleft()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh -= 1
                    queue.append((nr, nc))
    return minutes if fresh == 0 else -1
