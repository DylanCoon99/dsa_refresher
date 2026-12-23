from itertools import combinations

import pytest

from dsa_helpers import assert_fast, rand_int, rng
from min_cost_connect_points import minCostConnectPoints


def dist(p, a, b):
    return abs(p[a][0] - p[b][0]) + abs(p[a][1] - p[b][1])


# Brute force: try every set of n - 1 edges and keep the cheapest one that connects all the points.
def brute(p):
    n = len(p)
    if n == 1:
        return 0
    edges = list(combinations(range(n), 2))
    best = 10**9
    for pick in combinations(edges, n - 1):
        label = list(range(n))
        cost = 0
        for a, b in pick:
            cost += dist(p, a, b)
            frm, to = label[a], label[b]
            label = [to if x == frm else x for x in label]
        if all(x == label[0] for x in label):
            best = min(best, cost)
    return best


def check(points, expected):
    got = minCostConnectPoints(points)
    assert got == expected, f"minCostConnectPoints({points}) returned {got!r}, expected {expected}"


def test_examples():
    check([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]], 20)
    check([[3, 12], [-2, 5], [-4, 1]], 18)
    check([[5, 5]], 0)


@pytest.mark.parametrize("points", [[[0, 0]], [[-1_000_000, 1_000_000]]], ids=["origin", "extreme corner"])
def test_single_point(points):
    check(points, 0)


@pytest.mark.parametrize(
    "points, expected",
    [
        ([[0, 0], [3, 4]], 7),
        ([[-5, -5], [5, 5]], 20),
        ([[-1_000_000, -1_000_000], [1_000_000, 1_000_000]], 4_000_000),
    ],
    ids=["small", "negative to positive", "opposite extreme corners"],
)
def test_two_points(points, expected):
    check(points, expected)


@pytest.mark.parametrize(
    "points, expected",
    [
        # On a line the cheapest tree is the chain of neighbours: total = max - min.
        ([[0, 0], [5, 0], [2, 0], [9, 0]], 9),
        ([[4, -3], [4, 10], [4, 0], [4, 2]], 13),
        ([[0, 0], [1, 1], [2, 2], [3, 3]], 6),
    ],
    ids=["horizontal line", "vertical line", "diagonal line"],
)
def test_collinear_points(points, expected):
    check(points, expected)


def test_a_square():
    check([[0, 0], [0, 10], [10, 0], [10, 10]], 30)


def test_randomized_vs_spanning_tree_enumeration():
    for _ in range(200):
        n = rand_int(1, 6)
        used = set()
        p = []
        while len(p) < n:
            x, y = rand_int(-10, 10), rand_int(-10, 10)
            if (x, y) not in used:
                used.add((x, y))
                p.append([x, y])
        check(p, brute(p))


def test_large_input():
    # 1000 points on a 25 x 40 lattice with spacing 1000, in shuffled order. Every lattice neighbour is
    # exactly 1000 away and every other pair is farther, so a spanning tree of 999 edges of length 1000
    # is optimal: the answer is 999 * 1000.
    spacing, w, h = 1000, 25, 40
    ox, oy = rand_int(-500_000, -1000), rand_int(-500_000, -1000)
    p = [[ox + i * spacing, oy + j * spacing] for i in range(w) for j in range(h)]
    rng().shuffle(p)
    assert len(p) == 1000
    with assert_fast(2.0):
        got = minCostConnectPoints(p)
    assert got == 999 * spacing, f"minCostConnectPoints on the 1000-point lattice returned {got!r}, expected {999 * spacing}"
