from __future__ import annotations


class GraphNode:
    def __init__(self, val: int = 0):
        self.val = val
        self.neighbors: list[GraphNode] = []


# Return a deep copy of the connected graph reachable from `node` (None for None).
def cloneGraph(node: GraphNode | None) -> GraphNode | None:
    # TODO: implement
    return None
