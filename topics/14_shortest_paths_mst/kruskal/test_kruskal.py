import pytest

from dsa_helpers import assert_fast, rand_int, rng
from kruskal import kruskalMstWeight


# Brute force: Prim's algorithm in O(V^2) on an adjacency matrix (parallel edges keep the minimum).
def brute_prim(n, edges):
    NONE = 4_000_000_000_000
    w = [[NONE] * n for _ in range(n)]
    for u, v, c in edges:
        if u == v:
            continue
        w[u][v] = min(w[u][v], c)
        w[v][u] = min(w[v][u], c)
    inside = [False] * n
    best = [NONE] * n
    best[0] = 0
    total = 0
    for _ in range(n):
        u = -1
        for v in range(n):
            if not inside[v] and (u == -1 or best[v] < best[u]):
                u = v
        if best[u] == NONE:
            return -1
        inside[u] = True
        total += best[u]
        for v in range(n):
            if not inside[v] and w[u][v] < best[v]:
                best[v] = w[u][v]
    return total


def check(n, edges, expected):
    got = kruskalMstWeight(n, list(edges))
    assert got == expected, f"kruskalMstWeight({n}, {edges}) returned {got!r}, expected {expected}"


def test_examples():
    check(4, [(0, 1, 1), (1, 2, 2), (0, 2, 3), (2, 3, 4)], 7)
    check(4, [(0, 1, 5), (2, 3, 6)], -1)
    check(3, [(0, 1, -2), (1, 2, -3), (0, 2, 1)], -5)


@pytest.mark.parametrize(
    "n, edges",
    [
        (2, []),
        (3, [(0, 1, 1)]),
        (5, [(0, 1, 1), (1, 2, 1), (0, 2, 1), (3, 3, 1)]),
        # Enough edges but they all sit inside one component.
        (4, [(0, 1, 1), (1, 2, 1), (0, 2, 1), (0, 2, 7)]),
    ],
    ids=["no edges", "one edge, one vertex left out", "a triangle plus a self-loop elsewhere", "all edges inside one component"],
)
def test_disconnected_graphs_return_minus_one(n, edges):
    check(n, edges, -1)


@pytest.mark.parametrize(
    "edges",
    [[], [(0, 0, 5)], [(0, 0, -5)]],
    ids=["no edges", "positive self-loop", "negative self-loop"],
)
def test_single_vertex(edges):
    check(1, edges, 0)


@pytest.mark.parametrize(
    "n, edges, expected",
    [
        (2, [(0, 1, -7)], -7),
        # The total of a connected graph may be exactly -1; that is a weight, not "disconnected".
        (3, [(0, 1, -3), (1, 2, 2), (0, 2, 5)], -1),
        (4, [(0, 1, -10), (1, 2, -10), (2, 3, -10), (0, 3, -1), (0, 2, 4)], -30),
    ],
    ids=["one negative edge", "total is exactly -1", "all-negative cycle"],
)
def test_negative_weights(n, edges, expected):
    check(n, edges, expected)


@pytest.mark.parametrize(
    "n, edges, expected",
    [
        (2, [(0, 1, 9), (1, 0, 4), (0, 1, 6)], 4),
        (3, [(0, 0, -100), (0, 1, 2), (1, 1, -100), (1, 2, 3), (2, 2, -100)], 5),
    ],
    ids=["parallel edges", "negative self-loops"],
)
def test_parallel_edges_and_self_loops(n, edges, expected):
    check(n, edges, expected)


def test_large_weights():
    pos = [(i, i + 1, 1_000_000_000) for i in range(4)]
    check(5, pos, 4_000_000_000)
    neg = [(i, i + 1, -1_000_000_000) for i in range(4)]
    check(5, neg, -4_000_000_000)


def test_randomized_vs_prim():
    for _ in range(200):
        n = rand_int(1, 10)
        m = rand_int(0, 25)
        edges = [(rand_int(0, n - 1), rand_int(0, n - 1), rand_int(-10, 10)) for _ in range(m)]
        check(n, edges, brute_prim(n, edges))


def test_large_input():
    # 10^5 vertices, 3*10^5 edges. A random spanning tree (vertex i attaches to a random earlier vertex,
    # then labels are shuffled) has weights in [1, 1000]. Every one of the 2*10^5 extra edges weighs more
    # than 1000, so each is the heaviest edge on the cycle it closes and is never in the MST.
    # Expected total = the sum of the tree weights.
    n, extra = 100_000, 200_001
    r = rng()
    p = list(range(n))
    r.shuffle(p)
    edges = []
    expected = 0
    for i in range(1, n):
        w = r.randint(1, 1000)
        expected += w
        edges.append((p[r.randint(0, i - 1)], p[i], w))
    for _ in range(extra):
        edges.append((r.randint(0, n - 1), r.randint(0, n - 1), r.randint(1001, 1_000_000_000)))
    r.shuffle(edges)
    assert len(edges) == n - 1 + extra
    with assert_fast(2.0):
        got = kruskalMstWeight(n, edges)
    assert got == expected, f"kruskalMstWeight on the 10^5-vertex graph returned {got!r}, expected {expected}"
