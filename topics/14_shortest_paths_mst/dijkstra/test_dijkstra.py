import pytest

from dijkstra import UNREACHABLE, dijkstra
from dsa_helpers import assert_fast, rand_int, rng, weighted_edges_to_graph


def build(n, edges):
    return weighted_edges_to_graph(n, edges, True)


# Brute force: Bellman-Ford over the edge list, n - 1 rounds.
def bellman_ford(n, edges, src):
    dist = [UNREACHABLE] * n
    dist[src] = 0
    for _ in range(n - 1):
        for u, v, w in edges:
            if dist[u] != UNREACHABLE and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    return dist


def check(n, edges, src, expected):
    got = dijkstra(n, build(n, edges), src)
    assert got == expected, f"dijkstra({n}, edges={edges}, src={src}) returned {got!r}, expected {expected!r}"


def test_examples():
    check(4, [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 5)], 0, [0, 3, 1, 8])
    check(3, [(0, 1, 7)], 0, [0, 7, UNREACHABLE])
    check(3, [(0, 1, 1_000_000_000), (1, 2, 1_000_000_000), (2, 0, 0)], 0, [0, 1_000_000_000, 2_000_000_000])


@pytest.mark.parametrize(
    "n, edges, src, expected",
    [
        (1, [], 0, [0]),
        (1, [(0, 0, 5)], 0, [0]),
    ],
    ids=["no edges", "a self-loop"],
)
def test_single_vertex(n, edges, src, expected):
    check(n, edges, src, expected)


def test_unreachable_vertices():
    # 0 -> 1 -> 2; vertices 3 and 4 only reach each other; vertex 5 is isolated.
    edges = [(0, 1, 2), (1, 2, 3), (3, 4, 1), (4, 3, 1)]
    check(6, edges, 0, [0, 2, 5, UNREACHABLE, UNREACHABLE, UNREACHABLE])
    # Edges are directed: from vertex 2 nothing is reachable except itself.
    check(6, edges, 2, [UNREACHABLE, UNREACHABLE, 0, UNREACHABLE, UNREACHABLE, UNREACHABLE])


@pytest.mark.parametrize(
    "n, edges, expected",
    [
        (5, [(0, 1, 0), (1, 2, 0), (0, 3, 4), (2, 3, 1), (3, 4, 0)], [0, 0, 0, 1, 1]),
        # A zero-weight cycle must not trap the search.
        (3, [(0, 1, 0), (1, 0, 0), (1, 2, 3)], [0, 0, 3]),
    ],
    ids=["zero-weight chain", "zero-weight cycle"],
)
def test_zero_weight_edges(n, edges, expected):
    check(n, edges, 0, expected)


def test_parallel_edges_and_self_loops():
    edges = [(0, 1, 9), (0, 1, 2), (0, 1, 5), (1, 1, 1), (1, 2, 4), (1, 2, 3), (0, 0, 0)]
    check(3, edges, 0, [0, 2, 5])


def test_large_weights():
    # A chain of weight-10^9 edges: distances 0, 1e9, 2e9, 3e9, 4e9, 5e9.
    chain = [(i, i + 1, 1_000_000_000) for i in range(5)]
    # A direct edge 0 -> 5 of weight 10^9 beats the 5*10^9 chain.
    check(6, chain + [(0, 5, 1_000_000_000)], 0, [0, 1_000_000_000, 2_000_000_000, 3_000_000_000, 4_000_000_000, 1_000_000_000])
    # Without the shortcut vertex 5 sits at 5e9.
    check(6, chain, 0, [0, 1_000_000_000, 2_000_000_000, 3_000_000_000, 4_000_000_000, 5_000_000_000])


def test_non_zero_source():
    check(4, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 0, 1)], 2, [2, 3, 0, 1])


def test_randomized_vs_bellman_ford():
    for _ in range(200):
        n = rand_int(1, 10)
        m = rand_int(0, 30)
        edges = []
        for _ in range(m):
            w = 0 if rand_int(0, 3) == 0 else rand_int(0, 20)
            if rand_int(0, 9) == 0:
                w = rand_int(900_000_000, 1_000_000_000)
            edges.append((rand_int(0, n - 1), rand_int(0, n - 1), w))
        src = rand_int(0, n - 1)
        check(n, edges, src, bellman_ford(n, edges, src))


def test_large_input():
    # 10^5 vertices, 3*10^5 edges. A spine p[0] -> p[1] -> ... -> p[n-1] (p is a random relabeling) has
    # weights in [1, 10^4]; P[i] is the spine prefix sum. Every extra edge p[a] -> p[b] with a < b weighs
    # at least P[b] - P[a], so it never shortens anything, and every backward edge only leads to a
    # vertex whose spine distance is already smaller. Hence dist[p[i]] = P[i] exactly.
    n, extra = 100_000, 200_001
    r = rng()
    p = list(range(n))
    r.shuffle(p)
    P = [0] * n
    edges = []
    for i in range(n - 1):
        w = r.randint(1, 10_000)
        P[i + 1] = P[i] + w
        edges.append((p[i], p[i + 1], w))
    for _ in range(extra):
        a, b = r.randint(0, n - 1), r.randint(0, n - 1)
        if a == b:
            continue
        if a < b:
            edges.append((p[a], p[b], P[b] - P[a] + r.randint(0, 1000)))
        else:
            edges.append((p[a], p[b], r.randint(0, 1_000_000_000)))
    expected = [0] * n
    for i in range(n):
        expected[p[i]] = P[i]
    g = build(n, edges)
    with assert_fast(2.0):
        got = dijkstra(n, g, p[0])
    assert len(got) == n, f"dijkstra returned {len(got)} entries, expected {n}"
    assert got == expected, "dijkstra returned wrong distances on the 10^5-vertex graph"
