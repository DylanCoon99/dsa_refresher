# Approach: one iterative DFS computes discovery times tin[v] and low[v] (earliest discovery time reachable from v's
#           subtree through tree edges plus at most one back edge). A tree edge (p, c) is critical exactly when
#           low[c] > tin[p].
# Key insight: low[c] > tin[p] means nothing in c's subtree climbs back to p or above, so (p, c) is the only link.
# Time: O(V + E)  Space: O(V + E)
# Brute force: remove each connection and re-run a connectivity check, O(E * (V + E)).
def criticalConnections(n: int, connections: list[list[int]]) -> list[list[int]]:
    adj: list[list[tuple[int, int]]] = [[] for _ in range(n)]  # (neighbor, connection id)
    for i, (a, b) in enumerate(connections):
        adj[a].append((b, i))
        adj[b].append((a, i))
    tin = [-1] * n
    low = [0] * n
    out: list[list[int]] = []
    timer = 0
    for root in range(n):
        if tin[root] != -1:
            continue
        tin[root] = low[root] = timer
        timer += 1
        # Stack frames: [vertex, parent edge id, next adjacency index], one per vertex on the DFS path.
        stack = [[root, -1, 0]]
        while stack:
            frame = stack[-1]
            v, parent_edge, i = frame
            if i < len(adj[v]):
                frame[2] = i + 1
                to, eid = adj[v][i]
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
                if stack:
                    p = stack[-1][0]
                    low[p] = min(low[p], low[v])
                    if low[v] > tin[p]:
                        out.append([p, v])
    return out
