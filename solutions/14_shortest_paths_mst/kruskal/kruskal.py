# Approach: sort the edges by weight and take each edge that joins two different union-find components, until n - 1 edges are taken.
# Key insight: the lightest edge crossing any cut is safe (cut property), and an edge inside one component would close a cycle.
# Time: O(E log E)  Space: O(V + E)
# Brute force: Prim with an array scan for the nearest vertex, O(V^2).
def kruskalMstWeight(n: int, edges: list[tuple[int, int, int]]) -> int:
    parent = list(range(n))
    size = [1] * n

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # path halving
            x = parent[x]
        return x

    edges.sort(key=lambda e: e[2])
    total = 0
    taken = 0
    for u, v, w in edges:
        a, b = find(u), find(v)
        if a == b:
            continue
        if size[a] < size[b]:
            a, b = b, a
        parent[b] = a
        size[a] += size[b]
        total += w
        taken += 1
        if taken == n - 1:
            break
    return total if taken == n - 1 else -1
