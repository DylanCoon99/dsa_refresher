import pytest

from redundant_connection import findRedundantConnection
from dsa_helpers import rand_int, rng


# True if the edges, with edge `skip` removed, connect all n nodes (n - 1 edges that connect n nodes form a tree).
def leaves_tree(n, edges, skip):
    adj = [[False] * (n + 1) for _ in range(n + 1)]
    for i, (a, b) in enumerate(edges):
        if i != skip:
            adj[a][b] = adj[b][a] = True
    seen = [False] * (n + 1)
    stack = [1]
    seen[1] = True
    reached = 0
    while stack:
        u = stack.pop()
        reached += 1
        for v in range(1, n + 1):
            if adj[u][v] and not seen[v]:
                seen[v] = True
                stack.append(v)
    return reached == n


# Brute force: the last edge whose removal leaves a connected graph on n - 1 edges.
def brute(edges):
    n = len(edges)
    for i in range(n - 1, -1, -1):
        if leaves_tree(n, edges, i):
            return edges[i]
    return []


def check(edges, expected):
    got = findRedundantConnection(edges)
    assert got == expected, f"findRedundantConnection({edges}) returned {got!r}, expected {expected}"


def test_examples():
    check([[1, 2], [1, 3], [2, 3]], [2, 3])
    check([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]], [1, 4])
    check([[1, 2], [1, 3], [3, 2], [4, 1]], [3, 2])


@pytest.mark.parametrize(
    "edges, expected",
    [
        ([[1, 2], [2, 3], [3, 4], [4, 5], [5, 1]], [5, 1]),
        ([[1, 2], [1, 3], [1, 4], [3, 4]], [3, 4]),
    ],
    ids=["5-cycle, cycle edge last", "triangle on a star, cycle edge last"],
)
def test_cycle_edge_is_the_last_edge(edges, expected):
    check(edges, expected)


@pytest.mark.parametrize(
    "edges, expected",
    [
        ([[1, 2], [2, 3], [1, 3], [3, 4], [4, 5]], [1, 3]),
        ([[2, 3], [1, 2], [3, 1], [4, 1]], [3, 1]),
    ],
    ids=["cycle edge in the middle, pendants after", "cycle edge in the middle, pendant last"],
)
def test_cycle_edge_in_the_middle(edges, expected):
    check(edges, expected)


@pytest.mark.parametrize(
    "edges, expected",
    [
        ([[1, 2], [2, 3], [3, 1]], [3, 1]),
        ([[3, 1], [1, 2], [2, 3]], [2, 3]),
        ([[2, 3], [3, 1], [1, 2]], [1, 2]),
    ],
    ids=["rotation 0", "rotation 1", "rotation 2"],
)
def test_triangle_every_rotation(edges, expected):
    check(edges, expected)


@pytest.mark.parametrize(
    "edges, expected",
    [
        ([[1, 2], [2, 3], [3, 1]], [3, 1]),
        ([[2, 1], [3, 2], [1, 3]], [1, 3]),
    ],
    ids=["3-1", "1-3"],
)
def test_orientation_of_the_returned_edge_is_kept(edges, expected):
    check(edges, expected)


def test_pendant_edge_after_the_cycle_is_not_returned():
    check([[1, 2], [2, 3], [3, 1], [3, 4], [4, 5]], [3, 1])


def test_randomized_vs_remove_and_check():
    for _ in range(300):
        n = rand_int(3, 10)
        label = list(range(1, n + 1))
        rng().shuffle(label)
        edges = []
        has = set()

        def add(a, b):
            edges.append([a, b])
            has.add((a, b))
            has.add((b, a))

        for i in range(1, n):  # random tree: node i attaches to an earlier node
            a, b = label[rand_int(0, i - 1)], label[i]
            if rand_int(0, 1):
                a, b = b, a
            add(a, b)
        while True:  # one extra edge between two nodes that are not yet adjacent
            a, b = rand_int(1, n), rand_int(1, n)
            if a != b and (a, b) not in has:
                edges.append([a, b])
                break
        rng().shuffle(edges)
        check(edges, brute(edges))
