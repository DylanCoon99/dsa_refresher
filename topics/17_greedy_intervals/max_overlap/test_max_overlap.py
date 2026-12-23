import pytest

from dsa_helpers import assert_fast, rand_int, rng
from max_overlap import maxOverlap


# The maximum is always reached at some start point, so count the intervals containing each start.
def brute(intervals):
    best = 0
    for p in intervals:
        cnt = sum(1 for q in intervals if q[0] <= p[0] < q[1])
        best = max(best, cnt)
    return best


def test_examples():
    assert maxOverlap([[1, 4], [2, 5], [3, 6]]) == 3
    assert maxOverlap([[1, 3], [3, 5]]) == 1
    assert maxOverlap([[1, 10], [2, 3], [4, 5]]) == 2


@pytest.mark.parametrize(
    "intervals, expected",
    [
        ([], 0),
        ([[5, 9]], 1),
        ([[1, 2], [2, 3], [3, 4], [4, 5]], 1),  # touching intervals do not overlap
        ([[3, 5], [1, 3]], 1),
        ([[2, 7], [2, 7], [2, 7], [2, 7]], 4),  # identical intervals
        ([[0, 1], [0, 1]], 2),
        ([[1, 10], [2, 9], [3, 8], [4, 7]], 4),  # nested intervals
        ([[6, 9], [1, 4], [3, 7], [2, 5]], 3),  # unsorted input
        # At time 4: [1,4) ends and [4,8) starts; [2,6) stays, so the count there is 2, never 3.
        ([[1, 4], [4, 8], [2, 6]], 2),
        ([[0, 10**9], [10**9 - 1, 10**9]], 2),  # large coordinates
    ],
    ids=[
        "empty",
        "single interval",
        "touching chain",
        "touching, reversed order",
        "identical, four",
        "identical, two",
        "nested",
        "unsorted",
        "end and start at the same time",
        "large coordinates",
    ],
)
def test_edge_cases(intervals, expected):
    assert maxOverlap(intervals) == expected


def test_randomized_vs_brute_force():
    for trial in range(300):
        intervals = []
        for _ in range(rand_int(1, 10)):
            a = rand_int(0, 15)
            intervals.append([a, a + rand_int(1, 6)])
        assert maxOverlap(intervals) == brute(intervals), f"trial {trial}: intervals={intervals}"


def test_large_input():
    # [i, i + h) for i = 0..n-1. A point p in [0, n-1] is covered by min(p + 1, h) of them,
    # so the maximum is h (reached from p = h - 1 on).
    n, h = 100_000, 50_000
    staircase = [[i, i + h] for i in range(n)]
    rng().shuffle(staircase)
    with assert_fast(2.0):
        got = maxOverlap(staircase)
    assert got == h

    # Back-to-back intervals touch but never overlap.
    chain = [[2 * i, 2 * i + 2] for i in range(n)]
    rng().shuffle(chain)
    with assert_fast(2.0):
        got = maxOverlap(chain)
    assert got == 1
