import pytest

from k_closest_points import kClosest
from dsa_helpers import rand_int, assert_fast


def dist2(p):
    return p[0] * p[0] + p[1] * p[1]


# Brute force: sort by distance and keep the first k.
def brute(points, k):
    return sorted(points, key=dist2)[:k]


# True when the k-th and (k+1)-th closest points tie, i.e. the answer would not be unique.
def ambiguous(points, k):
    if k >= len(points):
        return False
    ordered = sorted(points, key=dist2)
    return dist2(ordered[k - 1]) == dist2(ordered[k])


# Sort by value so any order of the answer compares equal.
def check(points, k, expected):
    got = kClosest(points, k)
    assert sorted(got) == sorted(expected), f"got {got!r}"


def test_examples():
    check([[1, 3], [-2, 2]], 1, [[-2, 2]])
    check([[3, 3], [5, -1], [-2, 4]], 2, [[3, 3], [-2, 4]])
    check([[0, 0], [1, 1]], 2, [[0, 0], [1, 1]])


@pytest.mark.parametrize(
    "points, k, expected",
    [
        ([[7, -7]], 1, [[7, -7]]),
        ([[5, 5], [-1, 0], [0, 3], [2, 2]], 4, [[5, 5], [-1, 0], [0, 3], [2, 2]]),
        ([[-5, -5], [-1, -2], [-3, 0], [4, -4]], 2, [[-1, -2], [-3, 0]]),
        ([[10000, 10000], [-10000, -10000], [10000, -9999], [0, 0]], 2, [[0, 0], [10000, -9999]]),
        ([[0, 0], [0, 0], [9, 9]], 2, [[0, 0], [0, 0]]),
        ([[9, 9], [8, 8], [7, 7], [1, 0]], 1, [[1, 0]]),
    ],
    ids=[
        "single point",
        "k equals n returns everything",
        "negative coordinates",
        "extreme coordinates",
        "points on the origin and equal duplicates inside the answer",
        "the closest point is last",
    ],
)
def test_edge_cases(points, k, expected):
    check(points, k, expected)


def test_randomized_vs_brute_force():
    tested = 0
    while tested < 300:
        n = rand_int(1, 25)
        pts = [[rand_int(-30, 30), rand_int(-30, 30)] for _ in range(n)]
        k = rand_int(1, n)
        if ambiguous(pts, k):
            continue  # the answer must be unique
        check(pts, k, brute(pts, k))
        tested += 1


def test_large_input():
    # 10^5 points, k = 10. The ten closest are planted at distinct small distances (squared
    # distance <= 200); every other point has |x|, |y| >= 100 (squared distance >= 20000), so the
    # answer is unique and known in advance. An O(n log n) sort also passes this test.
    n, k = 100_000, 10
    pts = []
    for _ in range(n):
        x, y = rand_int(100, 10_000), rand_int(100, 10_000)
        if rand_int(0, 1):
            x = -x
        if rand_int(0, 1):
            y = -y
        pts.append([x, y])
    expected = []
    for j in range(1, k + 1):
        pos = j * 9973 % n  # 9973 is coprime to 10^5: distinct slots
        pts[pos] = [j, -j]
        expected.append([j, -j])
    with assert_fast(2.0):
        got = kClosest(pts, k)
    assert sorted(got) == sorted(expected), f"got {got!r}"
