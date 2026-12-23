from itertools import permutations

import pytest

from kahn_topo import topoSortKahn
from dsa_helpers import rand_int, rng, assert_fast


# True when `order` is a permutation of 0..n-1 in which every edge goes forward.
def valid_order(n, edges, order):
    if len(order) != n:
        return False
    pos = [-1] * n
    for i, v in enumerate(order):
        if not 0 <= v < n or pos[v] != -1:
            return False
        pos[v] = i
    return all(pos[u] < pos[v] for u, v in edges)


def check_dag(n, edges):
    got = topoSortKahn(n, edges)
    assert valid_order(n, edges, got), f"{got!r} is not a valid topological order of {n} vertices for {edges}"


def check_cycle(n, edges):
    got = topoSortKahn(n, edges)
    assert got == [], f"expected [] for a graph with a cycle, got {got!r}"


# Brute force: a valid order exists iff some permutation puts every edge forward.
def has_order(n, edges):
    return any(valid_order(n, edges, p) for p in permutations(range(n)))


def test_examples():
    check_dag(4, [(0, 1), (0, 2), (1, 3), (2, 3)])
    check_dag(3, [(2, 1), (1, 0)])
    assert topoSortKahn(3, [(2, 1), (1, 0)]) == [2, 1, 0]  # the only valid order
    check_cycle(3, [(0, 1), (1, 2), (2, 0)])


@pytest.mark.parametrize(
    "n, edges",
    [
        (5, []),
        (4, [(0, 1), (0, 2), (1, 3), (2, 3)]),
        (7, [(0, 1), (1, 2), (3, 4), (5, 6), (4, 6)]),
        (4, [(0, 1), (0, 1), (0, 2), (1, 3), (2, 3), (2, 3)]),
        (4, [(3, 2), (2, 1), (1, 0)]),
    ],
    ids=[
        "no edges: every vertex appears",
        "diamond",
        "multiple components",
        "repeated edges",
        "edges listed against the label order",
    ],
)
def test_dag_edge_cases(n, edges):
    check_dag(n, edges)


def test_single_vertex():
    assert topoSortKahn(1, []) == [0]


@pytest.mark.parametrize(
    "n, edges",
    [
        (1, [(0, 0)]),
        (3, [(0, 1), (1, 1)]),
        (2, [(0, 1), (1, 0)]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 1), (3, 4)]),
        (6, [(0, 1), (2, 3), (3, 4), (4, 2)]),
    ],
    ids=[
        "self-loop is a cycle",
        "self-loop on a later vertex",
        "2-cycle",
        "cycle hidden behind a valid prefix",
        "cycle in one component, other component is a DAG",
    ],
)
def test_cycle_edge_cases(n, edges):
    check_cycle(n, edges)


def test_randomized_vs_permutation_brute_force():
    for _ in range(300):
        n, m = rand_int(1, 7), rand_int(0, 9)
        edges = [(rand_int(0, n - 1), rand_int(0, n - 1)) for _ in range(m)]
        if has_order(n, edges):
            check_dag(n, edges)
        else:
            check_cycle(n, edges)


def test_large_input():
    # A chain over 10^5 vertices with shuffled labels: perm[0] -> perm[1] -> ... -> perm[n-1].
    # The only valid order is perm itself.
    n = 100_000
    perm = list(range(n))
    rng().shuffle(perm)
    edges = [(perm[i], perm[i + 1]) for i in range(n - 1)]
    rng().shuffle(edges)
    with assert_fast(2.0):
        got = topoSortKahn(n, edges)
    assert got == perm
