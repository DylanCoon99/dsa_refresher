# Approach: one iterative DFS records discovery times tin[v] and low[v] (the earliest discovery time reachable
#           from v's subtree using at most one back edge). A tree edge (p, c) is a bridge when low[c] > tin[p]; a
#           non-root p is a cut vertex when some child has low[c] >= tin[p]; a root is one when it has 2+ DFS children.
# Key insight: skip the parent by EDGE INDEX, not by parent vertex, or a doubled edge would wrongly look like a bridge.
# Time: O(V + E)  Space: O(V + E)
# Brute force: delete each edge (or vertex) and count components again, O(E * (V + E)).
def _tarjan(n: int, adj: list[list[int]]) -> tuple[list[tuple[int, int]], list[bool]]:
    # Give each undirected edge one id: the k-th copy of the pair seen from the smaller endpoint matches the
    # k-th copy seen from the larger one.
    arcs: list[list[tuple[int, int]]] = [[] for _ in range(n)]  # (neighbor, edge id)
    ids: dict[tuple[int, int, int], int] = {}
    copies: dict[tuple[int, int], int] = {}
    for u in range(n):
        for v in adj[u]:
            k = copies.get((u, v), 0)
            copies[(u, v)] = k + 1
            if u < v:
                ids[(u, v, k)] = len(ids)
                arcs[u].append((v, ids[(u, v, k)]))
            else:
                arcs[u].append((v, ids[(v, u, k)]))

    tin = [-1] * n
    low = [0] * n
    bridges: list[tuple[int, int]] = []
    cut = [False] * n
    timer = 0
    for root in range(n):
        if tin[root] != -1:
            continue
        tin[root] = low[root] = timer
        timer += 1
        children = 0
        # Stack frames: [vertex, parent edge id, next arc index], one per vertex on the DFS path.
        stack = [[root, -1, 0]]
        while stack:
            frame = stack[-1]
            v, parent_edge, i = frame
            if i < len(arcs[v]):
                frame[2] = i + 1
                to, eid = arcs[v][i]
                if eid == parent_edge:
                    continue
                if tin[to] != -1:
                    low[v] = min(low[v], tin[to])
                else:
                    tin[to] = low[to] = timer
                    timer += 1
                    stack.append([to, eid, 0])
            else:
                stack.pop()
                if not stack:
                    break
                p, p_parent_edge, _ = stack[-1]
                low[p] = min(low[p], low[v])
                if low[v] > tin[p]:
                    bridges.append((min(p, v), max(p, v)))
                if p_parent_edge != -1:
                    if low[v] >= tin[p]:
                        cut[p] = True
                else:
                    children += 1
        if children >= 2:
            cut[root] = True
    return bridges, cut


def findBridges(n: int, adj: list[list[int]]) -> list[tuple[int, int]]:
    return _tarjan(n, adj)[0]


def findArticulationPoints(n: int, adj: list[list[int]]) -> list[int]:
    cut = _tarjan(n, adj)[1]
    return [v for v in range(n) if cut[v]]
