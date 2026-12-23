from collections import deque

import pytest

from clone_graph import cloneGraph, GraphNode
from dsa_helpers import rand_int


# Owns the original graph for the duration of a test. Nodes have values 1..n.
class Original:
    # adj[i] lists the values (1-based) of node i+1's neighbors.
    def __init__(self, adj):
        self.nodes = [GraphNode(i + 1) for i in range(len(adj))]
        for i, neighbors in enumerate(adj):
            for v in neighbors:
                self.nodes[i].neighbors.append(self.nodes[v - 1])

    def root(self):
        return self.nodes[0] if self.nodes else None


# Checks that `copy` is an independent, structurally identical copy of the graph in `orig`.
def check_deep_copy(orig, copy):
    assert copy is not None, "expected a copy of the graph, got None"
    assert copy.val == orig.root().val, f"root value {copy.val}, expected {orig.root().val}"
    originals = {id(n) for n in orig.nodes}
    by_val = {copy.val: copy}  # clone node for each value
    seen = {id(copy)}
    queue = deque([copy])
    visited = 0
    while queue:
        cur = queue.popleft()
        visited += 1
        assert id(cur) not in originals, f"node {cur.val} of the copy is a node of the original"
        assert 1 <= cur.val <= len(orig.nodes), f"unexpected value {cur.val} in the copy"
        o = orig.nodes[cur.val - 1]
        # same adjacency, same order
        assert len(cur.neighbors) == len(o.neighbors), f"node {cur.val} has {len(cur.neighbors)} neighbors, expected {len(o.neighbors)}"
        for i, nb in enumerate(cur.neighbors):
            assert nb is not None, f"node {cur.val} has a None neighbor"
            assert nb.val == o.neighbors[i].val, f"node {cur.val}: neighbor {i} is {nb.val}, expected {o.neighbors[i].val}"
            if nb.val not in by_val:
                by_val[nb.val] = nb
            else:
                # one clone per original: the graph's cycles are preserved
                assert by_val[nb.val] is nb, f"value {nb.val} was cloned more than once"
            if id(nb) not in seen:
                seen.add(id(nb))
                queue.append(nb)
        # more distinct clones than originals: nodes were duplicated
        assert visited <= len(orig.nodes), "the copy has more nodes than the original"
    assert visited == len(orig.nodes), f"the copy has {visited} nodes, expected {len(orig.nodes)}"


def test_examples():
    # The 4-cycle 1-2-3-4-1 (undirected: each edge appears in both lists).
    g = Original([[2, 4], [1, 3], [2, 4], [1, 3]])
    check_deep_copy(g, cloneGraph(g.root()))


def test_none():
    assert cloneGraph(None) is None


@pytest.mark.parametrize(
    "adj",
    [
        [[]],
        [[2], [1]],
        [[1, 2], [1]],
        [[2], [1, 3], [2, 4], [3]],
        [[2], [3], [1]],
        [[2, 3, 4], [1, 3, 4], [1, 2, 4], [1, 2, 3]],
    ],
    ids=[
        "a single node",
        "two nodes",
        "a node with a self-loop",
        "a path",
        "a directed cycle",
        "a complete graph on 4 nodes",
    ],
)
def test_edge_cases(adj):
    g = Original(adj)
    check_deep_copy(g, cloneGraph(g.root()))


def test_cloning_does_not_change_the_original():
    g = Original([[2, 4], [1, 3], [2, 4], [1, 3]])
    copy = cloneGraph(g.root())
    assert copy is not None
    copy.val = 99
    copy.neighbors.clear()
    assert g.root().val == 1
    assert len(g.root().neighbors) == 2
    assert len(g.nodes[1].neighbors) == 2


def test_randomized_connected_graphs():
    for _ in range(100):
        n = rand_int(1, 9)
        adj = [[] for _ in range(n)]
        for v in range(2, n + 1):  # a random tree keeps every node reachable from node 1
            u = rand_int(1, v - 1)
            adj[u - 1].append(v)
            adj[v - 1].append(u)
        for _ in range(rand_int(0, 8)):
            u, v = rand_int(1, n), rand_int(1, n)  # may add self-loops or repeated edges
            adj[u - 1].append(v)
            if rand_int(0, 1):
                adj[v - 1].append(u)
        g = Original(adj)
        check_deep_copy(g, cloneGraph(g.root()))
