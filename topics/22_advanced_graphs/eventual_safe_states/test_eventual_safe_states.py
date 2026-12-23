import pytest

from eventual_safe_states import eventualSafeNodes
from dsa_helpers import rand_int, rng, assert_fast


# Brute force: reach[u][v] = v can be reached from u by one or more edges (Floyd-Warshall closure).
# u is unsafe exactly when it can reach some vertex v that can reach itself (a cycle, possibly a self-loop).
def brute_force(g):
    n = len(g)
    reach = [[False] * n for _ in range(n)]
    for u in range(n):
        for v in g[u]:
            reach[u][v] = True
    for k in range(n):
        for i in range(n):
            if reach[i][k]:
                for j in range(n):
                    if reach[k][j]:
                        reach[i][j] = True
    safe = []
    for u in range(n):
        unsafe = reach[u][u] or any(reach[u][v] and reach[v][v] for v in range(n))
        if not unsafe:
            safe.append(u)
    return safe


def test_examples():
    # 0 -> 1, 2; 1 -> 2, 3; 2 -> 5; 3 -> 0; 4 -> 5; 5, 6 terminal. The cycle 0 -> 1 -> 3 -> 0 poisons 0, 1, 3.
    assert eventualSafeNodes([[1, 2], [2, 3], [5], [0], [5], [], []]) == [2, 4, 5, 6]
    # Every vertex of a 4-cycle plus a vertex pointing into it is unsafe.
    assert eventualSafeNodes([[1], [2], [3], [0], [0]]) == []


@pytest.mark.parametrize(
    "graph, expected",
    [
        ([], []),
        ([[]], [0]),
        ([[0]], []),
        ([[1], [1], []], [2]),
        ([[], [], []], [0, 1, 2]),
        ([[1], [2], [3], []], [0, 1, 2, 3]),
        # 0 -> 1 (terminal) and 0 -> 2; 2 <-> 3 is a cycle.
        ([[1, 2], [], [3], [2]], [1]),
        # 0 -> 1 -> 2 (terminal); 3 -> 0 and 3 -> 3 (self-loop).
        ([[1], [2], [], [0, 3]], [0, 1, 2]),
        ([[1, 2], [3], [3], []], [0, 1, 2, 3]),
        # 3 -> 2 -> 1 -> 0 (terminal); labels are in reverse order of the edges.
        ([[], [0], [1], [2]], [0, 1, 2, 3]),
    ],
    ids=[
        "no vertices",
        "a single terminal vertex",
        "a self-loop is unsafe",
        "a vertex pointing at a self-loop is unsafe too",
        "all vertices terminal",
        "a chain ending at a terminal vertex is all safe",
        "a vertex that leads into a cycle is unsafe even if it has a safe exit as well",
        "a vertex that only reaches the cycle's exit is safe",
        "a diamond DAG is all safe",
        "the result is sorted even when the safe vertices are discovered out of order",
    ],
)
def test_edge_cases(graph, expected):
    assert eventualSafeNodes(graph) == expected


def test_randomized_vs_brute_force():
    for trial in range(400):
        n = rand_int(1, 8)
        g = [[] for _ in range(n)]
        for u in range(n):
            for _ in range(rand_int(0, 2)):
                v = rand_int(0, n - 1)
                if v not in g[u]:
                    g[u].append(v)
        assert eventualSafeNodes(g) == brute_force(g), f"trial {trial}, graph = {g}"


def test_large_input():
    # 1600 vertices in two parts of 400 two-vertex layers each. Every vertex of a layer points at both
    # vertices of the next layer, so there are 2^400 distinct paths from the top. Part A ends at two terminal
    # vertices (everything is safe); in part B the last layer's two vertices point at each other (everything
    # is unsafe). Labels are shuffled. A search that re-explores paths instead of remembering each vertex's
    # verdict never finishes. The longest path has about 400 vertices, so a recursive DFS fits Python's limit.
    layers = 400
    n = 4 * layers
    perm = list(range(n))
    rng().shuffle(perm)
    g = [[] for _ in range(n)]
    expected = []
    for part in range(2):
        base = part * 2 * layers
        for l in range(layers):
            for s in range(2):
                u = perm[base + 2 * l + s]
                if l + 1 < layers:
                    g[u].append(perm[base + 2 * (l + 1)])
                    g[u].append(perm[base + 2 * (l + 1) + 1])
                elif part == 1:
                    g[u].append(perm[base + 2 * l + (1 - s)])
                if part == 0:
                    expected.append(u)
    expected.sort()
    with assert_fast(2.0):
        got = eventualSafeNodes(g)
    assert len(got) == len(expected)
    assert got == expected
