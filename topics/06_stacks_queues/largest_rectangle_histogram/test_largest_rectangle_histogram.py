import pytest

from largest_rectangle_histogram import largestRectangleArea
from dsa_helpers import rand_int, rand_list, assert_fast


def brute(h):
    n = len(h)
    best = 0
    for l in range(n):
        mn = h[l]
        for r in range(l, n):
            mn = min(mn, h[r])
            best = max(best, mn * (r - l + 1))
    return best


@pytest.mark.parametrize(
    "heights, want",
    [
        ([2, 1, 5, 6, 2, 3], 10),
        ([2, 4], 4),
        ([3, 0, 3, 3], 6),
    ],
)
def test_examples(heights, want):
    assert largestRectangleArea(heights) == want


@pytest.mark.parametrize(
    "heights, want",
    [
        pytest.param([7], 7, id="single bar"),
        pytest.param([0], 0, id="single zero bar"),
        pytest.param([4, 4, 4, 4], 16, id="all equal"),
        pytest.param([1, 2, 3, 4, 5], 9, id="increasing"),
        pytest.param([5, 4, 3, 2, 1], 9, id="decreasing"),
        pytest.param([0, 0], 0, id="zeros: all zero"),
        pytest.param([0, 5, 0], 5, id="zeros: single bar between zeros"),
        pytest.param([2, 0, 2, 2, 0, 2, 2, 2], 6, id="zeros split the histogram"),
        pytest.param([6, 1, 6], 6, id="valley: widest rectangle uses the lowest bar"),
        pytest.param([1, 3, 3, 3], 9, id="rectangle ending at the last bar"),
        pytest.param([10_000] * 1000, 10_000_000, id="maximum heights"),
    ],
)
def test_edge_cases(heights, want):
    assert largestRectangleArea(heights) == want


def test_randomized_vs_brute_force():
    for _ in range(400):
        h = rand_list(rand_int(1, 25), 0, rand_int(1, 15))
        assert largestRectangleArea(h) == brute(h), f"heights={h}"


def test_large_input():
    # 10^5 bars of height 1: the answer is the whole width. Expanding from every bar costs ~5*10^9 steps.
    n = 100_000
    heights = [1] * n
    with assert_fast(2.0):
        got = largestRectangleArea(heights)
    assert got == n
