import pytest

from is_bipartite import isBipartite
from dsa_helpers import rand_int


# Brute force: try every assignment of the vertices to two groups.
def brute(g):
    n = len(g)
    for mask in range(1 << n):
        if all(((mask >> v) & 1) != ((mask >> w) & 1) for v in range(n) for w in g[v]):
            return True
    return False


def cycle(n):
    g = [[] for _ in range(n)]
    for i in range(n):
        g[i].append((i + 1) % n)
        g[(i + 1) % n].append(i)
    return g


def check(g, expected):
    got = isBipartite(g)
    assert got is expected, f"isBipartite({g}) returned {got!r}, expected {expected}"


def test_examples():
    check([[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]], False)
    check([[1, 3], [0, 2], [1, 3], [0, 2]], True)
    check([[1], [0]], True)


@pytest.mark.parametrize(
    "g, expected",
    [
        ([[]], True),
        ([[], [], []], True),
        (cycle(3), False),
        (cycle(5), False),
        (cycle(9), False),
        (cycle(4), True),
        (cycle(6), True),
        (cycle(10), True),
        # Component {0,1} is an edge; component {2,3,4} is a triangle.
        ([[1], [0], [3, 4], [2, 4], [2, 3]], False),
        # Same, with the bad component listed first.
        ([[1, 2], [0, 2], [0, 1], [4], [3]], False),
        ([[1], [0], [3], [2], []], True),
        ([[], [], [3, 4], [2, 4], [2, 3]], False),
        ([[1], [0, 2], [1, 3], [2]], True),
        ([[1, 2, 3, 4], [0], [0], [0], [0]], True),
        ([[2, 3, 4], [2, 3, 4], [0, 1], [0, 1], [0, 1]], True),
        ([[1, 2, 3], [0, 2, 3], [0, 1, 3], [0, 1, 2]], False),
    ],
    ids=[
        "single vertex",
        "isolated vertices only",
        "odd cycle 3",
        "odd cycle 5",
        "odd cycle 9",
        "even cycle 4",
        "even cycle 6",
        "even cycle 10",
        "disconnected, triangle component listed last",
        "disconnected, triangle component listed first",
        "disconnected, all components bipartite",
        "odd cycle behind isolated vertices",
        "path",
        "star",
        "complete bipartite K2,3",
        "complete graph K4",
    ],
)
def test_edge_cases(g, expected):
    check(g, expected)


def test_randomized_vs_2_to_the_n_brute_force():
    for _ in range(300):
        n, m = rand_int(1, 9), rand_int(0, 12)
        edges = set()
        for _ in range(m):
            u, v = rand_int(0, n - 1), rand_int(0, n - 1)
            if u != v:
                edges.add((min(u, v), max(u, v)))
        g = [[] for _ in range(n)]
        for u, v in sorted(edges):
            g[u].append(v)
            g[v].append(u)
        check(g, brute(g))
