from collections import deque


# Approach: count incoming edges per vertex, repeatedly remove a vertex with none (queue) and decrement
#           its successors; if fewer than n vertices come out, a cycle remains.
# Key insight: a vertex with in-degree 0 can safely go first, and a cycle is exactly what keeps every
#              remaining vertex's in-degree above 0.
# Time: O(V + E)  Space: O(V + E)
# Brute force: repeatedly rescan every edge to find a vertex with no remaining incoming edge, O(V * (V + E)).
def topoSortKahn(n: int, edges: list[tuple[int, int]]) -> list[int]:
    adj = [[] for _ in range(n)]
    indeg = [0] * n
    for u, v in edges:
        adj[u].append(v)
        indeg[v] += 1
    ready = deque(v for v in range(n) if indeg[v] == 0)
    order = []
    while ready:
        v = ready.popleft()
        order.append(v)
        for w in adj[v]:
            indeg[w] -= 1
            if indeg[w] == 0:
                ready.append(w)
    return order if len(order) == n else []
