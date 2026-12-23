from collections import deque


# Approach: two-color each component with BFS, giving every neighbor the opposite color; a neighbor
#           that already has the same color means an odd cycle.
# Key insight: a graph is bipartite exactly when it has no odd cycle, and BFS coloring finds one the
#              moment an edge joins two same-colored vertices.
# Time: O(V + E)  Space: O(V)
# Brute force: try all 2^V assignments of vertices to two groups and check every edge, O(2^V * E).
def isBipartite(graph: list[list[int]]) -> bool:
    color = [-1] * len(graph)
    for s in range(len(graph)):
        if color[s] != -1:
            continue
        color[s] = 0
        queue = deque([s])
        while queue:
            v = queue.popleft()
            for w in graph[v]:
                if color[w] == -1:
                    color[w] = 1 - color[v]
                    queue.append(w)
                elif color[w] == color[v]:
                    return False
    return True
