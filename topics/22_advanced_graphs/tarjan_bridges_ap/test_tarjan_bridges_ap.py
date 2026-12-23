import pytest

from tarjan_bridges_ap import findBridges, findArticulationPoints
from dsa_helpers import rand_int, rng, assert_fast


# Undirected graph from an edge list; a repeated edge appears twice in each endpoint's list.
def build(n, edges):
    g = [[] for _ in range(n)]
    for u, v in edges:
        g[u].append(v)
        g[v].append(u)
    return g


def sorted_bridges(n, g):
    got = findBridges(n, g)
    assert isinstance(got, list), f"expected a list of (min, max) pairs, got {got!r}"
    for b in got:
        assert len(b) == 2, f"expected a pair, got {b!r}"
    return sorted((b[0], b[1]) for b in got)


def sorted_aps(n, g):
    got = findArticulationPoints(n, g)
    assert isinstance(got, list), f"expected a list of vertices, got {got!r}"
    return sorted(got)


def expect_both(n, edges, bridges, aps):
    g = build(n, edges)
    assert sorted_bridges(n, g) == sorted(bridges), "bridges"
    assert sorted_aps(n, g) == sorted(aps), "articulation points"


# Number of connected components among the vertices other than dead_v, ignoring edge index dead_e.
def components(n, edges, dead_e, dead_v):
    p = list(range(n))

    def find(x):
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x

    for i, (u, v) in enumerate(edges):
        if i == dead_e or u == dead_v or v == dead_v:
            continue
        p[find(u)] = find(v)
    return sum(1 for v in range(n) if v != dead_v and find(v) == v)


# Brute force: an edge is a bridge if deleting it adds a component; a vertex is an articulation
# point if deleting it (and its edges) leaves more components among the other vertices.
def brute_force(n, edges):
    base = components(n, edges, -1, -1)
    bridges = []
    for i, (u, v) in enumerate(edges):
        if components(n, edges, i, -1) > base:
            bridges.append((min(u, v), max(u, v)))
    aps = [v for v in range(n) if components(n, edges, -1, v) > base]
    return sorted(bridges), aps


def test_examples():
    # Two triangles joined by the edge 2-3: that edge is the only bridge, its endpoints the only cut vertices.
    expect_both(6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (2, 3)], [(2, 3)], [2, 3])
    # A path 0-1-2-3: every edge is a bridge, the inner vertices are cut vertices.
    expect_both(4, [(0, 1), (1, 2), (2, 3)], [(0, 1), (1, 2), (2, 3)], [1, 2])


@pytest.mark.parametrize(
    "n, edges, bridges, aps",
    [
        (0, [], [], []),
        (1, [], [], []),
        (3, [], [], []),
        (2, [(0, 1)], [(0, 1)], []),
        (6, [(0, 1), (0, 2), (0, 3), (3, 4), (4, 5)], [(0, 1), (0, 2), (0, 3), (3, 4), (4, 5)], [0, 3, 4]),
        (3, [(2, 1), (1, 0)], [(1, 2), (0, 1)], [1]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], [], []),
        (7, [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 4), (3, 4)], [(3, 4)], [3, 4]),
        (5, [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 2)], [], [2]),
        (9, [(0, 1), (1, 2), (3, 4), (4, 5), (5, 3), (7, 8)], [(0, 1), (1, 2), (7, 8)], [1]),
        (3, [(0, 1), (0, 1), (1, 2)], [(1, 2)], [1]),
        (3, [(1, 2), (1, 0), (0, 1)], [(1, 2)], [1]),
        (4, [(0, 1), (1, 2), (1, 2), (2, 3)], [(0, 1), (2, 3)], [1, 2]),
    ],
    ids=[
        "no vertices",
        "one vertex",
        "three vertices, no edges",
        "a single edge: a bridge, but neither endpoint is a cut vertex",
        "a tree: every edge is a bridge",
        "the pair is reported as (min, max) even when given as (max, min)",
        "a cycle has no bridges and no cut vertices",
        "two cycles joined by an edge",
        "two cycles sharing one vertex: no bridge, one cut vertex",
        "a disconnected graph",
        "parallel edges: a doubled edge is not a bridge",
        "the same graph with the edges listed in a different order",
        "a doubled edge on a path makes that edge safe",
    ],
)
def test_edge_cases(n, edges, bridges, aps):
    expect_both(n, edges, bridges, aps)


def test_randomized_vs_brute_force():
    for trial in range(400):
        n = rand_int(1, 12)
        m = rand_int(0, 16) if n >= 2 else 0
        edges = []
        for _ in range(m):
            u, v = rand_int(0, n - 1), rand_int(0, n - 1)
            if u == v:
                continue  # no self-loops; repeated edges are allowed
            edges.append((u, v))
        bridges, aps = brute_force(n, edges)
        g = build(n, edges)
        assert sorted_bridges(n, g) == bridges, f"trial {trial}, n = {n}, edges = {edges}: bridges"
        assert sorted_aps(n, g) == aps, f"trial {trial}, n = {n}, edges = {edges}: articulation points"


# The Large graph, built once per test; returns (n, adjacency, expected bridges, expected cut vertices).
def make_large():
    # 2*10^4 vertices, 6*10^4 edges. Built as a tree of "blocks": a single vertex, or 2+ vertices
    # that are 2-edge-connected and 2-vertex-connected (a doubled edge, or a cycle plus extra
    # chords, some repeated). Blocks are joined by single edges, mostly in a long chain, so the
    # bridges and cut vertices are known from the construction. Labels and edge order are shuffled.
    n, target = 20_000, 60_000
    units = []
    nxt = 0
    while nxt < n:
        s = 1 if rand_int(0, 9) < 4 else rand_int(2, 8)
        s = min(s, n - nxt)
        units.append(list(range(nxt, nxt + s)))
        nxt += s
    edges = []
    bridge_deg = [0] * n
    block_size = [1] * n
    multi = []  # indices of units with >= 2 vertices
    for i, u in enumerate(units):
        k = len(u)
        for v in u:
            block_size[v] = k
        if k == 2:
            edges.append((u[0], u[1]))
            edges.append((u[0], u[1]))
        elif k >= 3:
            for j in range(k):
                edges.append((u[j], u[(j + 1) % k]))
        if k >= 2:
            multi.append(i)
    bridges = []
    for i in range(1, len(units)):
        parent = rand_int(max(0, i - 4), i - 1) if i % 3 == 0 else i - 1  # a long chain with short side branches
        a = units[parent][rand_int(0, len(units[parent]) - 1)]
        b = units[i][rand_int(0, len(units[i]) - 1)]
        edges.append((a, b))
        bridges.append((a, b))
        bridge_deg[a] += 1
        bridge_deg[b] += 1
    while len(edges) < target:
        u = units[multi[rand_int(0, len(multi) - 1)]]
        a, b = u[rand_int(0, len(u) - 1)], u[rand_int(0, len(u) - 1)]
        if a != b:
            edges.append((a, b))
    # A vertex's removal leaves (its bridge subtrees) + (the rest of its block, if any) components.
    aps = [v for v in range(n) if bridge_deg[v] + (1 if block_size[v] >= 2 else 0) >= 2]

    perm = list(range(n))
    rng().shuffle(perm)
    edges = [(perm[a], perm[b]) for a, b in edges]
    rng().shuffle(edges)
    bridges = sorted((min(perm[a], perm[b]), max(perm[a], perm[b])) for a, b in bridges)
    aps = sorted(perm[v] for v in aps)
    assert len(edges) == target
    return n, build(n, edges), bridges, aps


# The Large tests are the deliberate recursion lesson: the DFS is thousands of levels deep.
def test_large_bridges():
    n, g, bridges, _ = make_large()
    with assert_fast(2.0):
        raw = findBridges(n, g)
    got = sorted((b[0], b[1]) for b in raw)
    assert len(got) == len(bridges)
    assert got == bridges


def test_large_articulation_points():
    n, g, _, aps = make_large()
    with assert_fast(2.0):
        raw = findArticulationPoints(n, g)
    got = sorted(raw)
    assert len(got) == len(aps)
    assert got == aps
