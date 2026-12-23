# Approach: dense Prim: grow the tree from point 0, keeping for every outside point the cheapest Manhattan distance to the tree, and always add the closest outside point.
# Key insight: the graph is complete, so there is no need to build its n^2 edges; an array scan per step gives O(n^2) in total.
# Time: O(n^2)  Space: O(n)
# Brute force: try every set of n - 1 edges, or regrow the tree by rescanning every pair at each step, O(n^3).
def minCostConnectPoints(points: list[list[int]]) -> int:
    n = len(points)
    INF = float("inf")
    best = [INF] * n
    inside = [False] * n
    best[0] = 0
    total = 0
    for _ in range(n):
        u = -1
        for v in range(n):
            if not inside[v] and (u == -1 or best[v] < best[u]):
                u = v
        inside[u] = True
        total += best[u]
        ux, uy = points[u]
        for v in range(n):
            if not inside[v]:
                d = abs(ux - points[v][0]) + abs(uy - points[v][1])
                if d < best[v]:
                    best[v] = d
    return total
