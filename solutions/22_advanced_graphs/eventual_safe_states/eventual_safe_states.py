# Approach: Kahn's algorithm on the reversed graph. A vertex is safe once all its out-neighbors are safe, so start
#           from the terminal vertices and release a vertex when its remaining out-degree drops to zero.
# Key insight: "safe" is the opposite of "can reach a cycle", and each vertex only has to be released once.
#              (Equivalent: a three-color DFS that memoizes each verdict; reaching a gray vertex means a cycle.)
# Time: O(V + E)  Space: O(V + E)
# Brute force: a DFS that does not memoize verdicts re-explores shared paths, exponential on layered graphs.
def eventualSafeNodes(graph: list[list[int]]) -> list[int]:
    n = len(graph)
    remaining = [len(graph[u]) for u in range(n)]  # out-neighbors not yet proven safe
    rev: list[list[int]] = [[] for _ in range(n)]
    for u in range(n):
        for v in graph[u]:
            rev[v].append(u)
    queue = [u for u in range(n) if remaining[u] == 0]
    for v in queue:  # the list grows while we iterate: it is the queue
        for u in rev[v]:
            remaining[u] -= 1
            if remaining[u] == 0:
                queue.append(u)
    return sorted(queue)
