# Approach: add edges in order to a union-find; the first edge whose endpoints are already connected closes the only cycle and is returned.
# Key insight: the graph has exactly one cycle, and scanning left to right the edge that completes it is the last cycle edge in input order.
# Time: O(n alpha(n))  Space: O(n)
# Brute force: for each edge from the last backwards, remove it and check the rest is connected, O(n^2).
def findRedundantConnection(edges: list[list[int]]) -> list[int]:
    parent = list(range(len(edges) + 1))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # path halving
            x = parent[x]
        return x

    for e in edges:
        a, b = find(e[0]), find(e[1])
        if a == b:
            return e
        parent[a] = b
    return []
