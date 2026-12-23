import pytest

from container_most_water import maxArea
from dsa_helpers import rand_int, rand_list, assert_fast


def brute(h):
    best = 0
    for i in range(len(h)):
        for j in range(i + 1, len(h)):
            best = max(best, (j - i) * min(h[i], h[j]))
    return best


def test_examples():
    assert maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert maxArea([1, 1]) == 1
    assert maxArea([4, 3, 2, 1, 4]) == 16


@pytest.mark.parametrize(
    "height, want",
    [
        ([3, 7], 3),
        ([0, 0], 0),
        ([0] * 10, 0),
        ([5, 5, 5, 5, 5], 20),
        ([1, 2, 3, 4, 5, 6], 9),
        ([6, 5, 4, 3, 2, 1], 9),
        ([0, 0, 9, 9, 0, 0], 9),
        ([2, 100, 3, 2, 2, 2, 2, 2, 2, 2], 18),
        ([0, 5, 5, 0], 5),
        ([10000] * 1000, 999 * 10000),
    ],
    ids=[
        "two walls",
        "two zero walls",
        "all zeros",
        "all equal",
        "increasing",
        "decreasing",
        "best pair is adjacent",
        "one tall wall with short neighbours",
        "zero at an end",
        "maximum values",
    ],
)
def test_edge_cases(height, want):
    assert maxArea(height) == want


def test_randomized():
    for _ in range(400):
        h = rand_list(rand_int(2, 30), 0, 20)
        assert maxArea(h) == brute(h), f"height={h}"


def test_large_input():
    # 10^5 walls in [0, 5000] with 10000-high walls at both ends: the widest, tallest pair wins,
    # and an O(n^2) scan has to look at ~5*10^9 pairs.
    n = 100_000
    h = rand_list(n, 0, 5000)
    h[0] = h[-1] = 10_000
    with assert_fast(2.0):
        got = maxArea(h)
    assert got == 10_000 * (n - 1)
