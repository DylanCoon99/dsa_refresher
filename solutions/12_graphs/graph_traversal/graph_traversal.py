from collections import deque


# Approach: BFS with a queue and a visited list; DFS with an explicit stack that pushes neighbors in
#           reverse and marks a vertex visited when it is popped, which reproduces recursive preorder.
#           Grids use the same BFS on an implicit graph.
# Key insight: mark visited when you enqueue (BFS) or pop (DFS) so every vertex is processed once;
#              BFS layers are exactly the shortest unweighted distances.
# Time: O(V + E) for graphs, O(rows * cols) for grids  Space: O(V)
# Brute force: for each cell, run a fresh BFS from the start (gridDistances) or from that cell
#              (countRegions) with its own visited array, O((rows * cols)^2).
def bfsOrder(adj: list[list[int]], start: int) -> list[int]:
    seen = [False] * len(adj)
    seen[start] = True
    order = []
    queue = deque([start])
    while queue:
        v = queue.popleft()
        order.append(v)
        for w in adj[v]:
            if not seen[w]:
                seen[w] = True
                queue.append(w)
    return order


def dfsOrder(adj: list[list[int]], start: int) -> list[int]:
    seen = [False] * len(adj)
    order = []
    stack = [start]
    while stack:
        v = stack.pop()
        if seen[v]:
            continue
        seen[v] = True
        order.append(v)
        for w in reversed(adj[v]):
            if not seen[w]:
                stack.append(w)
    return order


def gridDistances(grid: list[str], sr: int, sc: int) -> list[list[int]]:
    rows, cols = len(grid), len(grid[0])
    dist = [[-1] * cols for _ in range(rows)]
    dist[sr][sc] = 0
    queue = deque([(sr, sc)])
    while queue:
        r, c = queue.popleft()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "." and dist[nr][nc] == -1:
                dist[nr][nc] = dist[r][c] + 1
                queue.append((nr, nc))
    return dist


def countRegions(grid: list[str]) -> int:
    rows, cols = len(grid), len(grid[0])
    seen = [[False] * cols for _ in range(rows)]
    regions = 0
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] != "." or seen[i][j]:
                continue
            regions += 1
            seen[i][j] = True
            stack = [(i, j)]
            while stack:
                r, c = stack.pop()
                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "." and not seen[nr][nc]:
                        seen[nr][nc] = True
                        stack.append((nr, nc))
    return regions
