# Approach: union-find over the nodes; start with n components and subtract one for every edge that joins two different sets.
# Key insight: each successful union lowers the component count by exactly one, and a repeated or cycle-closing edge never does.
# Time: O((n + E) alpha(n))  Space: O(n)
# Brute force: DFS/BFS from every unvisited node, O(n + E) as well; the union-find version also handles edges arriving one at a time.
def countComponents(n: int, edges: list[list[int]]) -> int:
    parent = list(range(n))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # path halving
            x = parent[x]
        return x

    count = n
    for u, v in edges:
        a, b = find(u), find(v)
        if a != b:
            parent[a] = b
            count -= 1
    return count
