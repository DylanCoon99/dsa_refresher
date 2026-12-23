from __future__ import annotations

from collections import deque


class GraphNode:
    def __init__(self, val: int = 0):
        self.val = val
        self.neighbors: list[GraphNode] = []


# Approach: BFS over the original graph, creating each clone the first time its original is seen
#           and recording original -> clone in a dict; wire each clone's neighbors through the dict.
# Key insight: the dict is both the visited set and the way to reuse an existing clone, which keeps
#              cycles from looping forever or duplicating nodes.
# Time: O(V + E)  Space: O(V)
# Brute force: no natural brute force; a naive recursive copy without the dict never terminates on a cycle.
def cloneGraph(node: GraphNode | None) -> GraphNode | None:
    if node is None:
        return None
    copy = {node: GraphNode(node.val)}
    queue = deque([node])
    while queue:
        cur = queue.popleft()
        for nb in cur.neighbors:
            if nb not in copy:
                copy[nb] = GraphNode(nb.val)
                queue.append(nb)
            copy[cur].neighbors.append(copy[nb])
    return copy[node]
