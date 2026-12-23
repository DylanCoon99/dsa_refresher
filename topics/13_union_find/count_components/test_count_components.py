import pytest

from count_components import countComponents
from dsa_helpers import rand_int


# Brute force: flood fill from every unvisited node over a full adjacency matrix.
def brute(n, edges):
    adj = [[False] * n for _ in range(n)]
    for u, v in edges:
        adj[u][v] = adj[v][u] = True
    seen = [False] * n
    comps = 0
    for s in range(n):
        if seen[s]:
            continue
        comps += 1
        stack = [s]
        seen[s] = True
        while stack:
            u = stack.pop()
            for v in range(n):
                if adj[u][v] and not seen[v]:
                    seen[v] = True
                    stack.append(v)
    return comps


def check(n, edges, expected):
    got = countComponents(n, edges)
    assert got == expected, f"countComponents({n}, {edges}) returned {got!r}, expected {expected}"


def test_examples():
    check(5, [[0, 1], [1, 2], [3, 4]], 2)
    check(4, [], 4)
    check(3, [[0, 1], [1, 0], [0, 1]], 2)


@pytest.mark.parametrize(
    "n, edges, expected",
    [
        (1, [], 1),
        (7, [], 7),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], 1),
        (4, [[0, 1], [0, 2], [0, 3]], 1),
        (3, [[0, 1], [1, 2], [2, 0]], 1),
        (4, [[0, 1], [0, 1], [1, 0], [2, 3], [2, 3]], 2),
        (2, [[1, 0], [0, 1]], 1),
        (6, [[4, 5], [0, 1], [2, 3], [1, 2], [3, 4]], 1),
        (6, [[1, 2], [2, 3]], 4),
    ],
    ids=[
        "no edges, one node",
        "no edges, seven nodes",
        "path, one component",
        "star, one component",
        "triangle, one component",
        "duplicate edges",
        "duplicate edges, both orientations",
        "components joined out of order",
        "isolated nodes next to a component",
    ],
)
def test_edge_cases(n, edges, expected):
    check(n, edges, expected)


def test_randomized_vs_flood_fill():
    for _ in range(300):
        n = rand_int(1, 12)
        m = rand_int(0, 14)
        edges = []
        if n >= 2:
            for _ in range(m):
                u, v = rand_int(0, n - 1), rand_int(0, n - 2)
                if v >= u:
                    v += 1  # v != u
                edges.append([u, v])
        check(n, edges, brute(n, edges))
