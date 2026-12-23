import pytest

from daily_temperatures import dailyTemperatures
from dsa_helpers import rand_int, rand_list, assert_fast


def brute(t):
    n = len(t)
    ans = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if t[j] > t[i]:
                ans[i] = j - i
                break
    return ans


@pytest.mark.parametrize(
    "temps, want",
    [
        ([73, 74, 75, 71, 69, 72, 76, 73], [1, 1, 4, 2, 1, 1, 0, 0]),
        ([30, 40, 50, 60], [1, 1, 1, 0]),
        ([5, 5, 6], [2, 1, 0]),
    ],
)
def test_examples(temps, want):
    assert dailyTemperatures(temps) == want


@pytest.mark.parametrize(
    "temps, want",
    [
        pytest.param([70], [0], id="single day"),
        pytest.param([90, 80, 70, 60], [0, 0, 0, 0], id="strictly decreasing gives all zeros"),
        pytest.param([50, 50, 50], [0, 0, 0], id="equal temperatures are not warmer"),
        pytest.param([50, 50, 51, 50], [2, 1, 0, 0], id="equal then warmer"),
        pytest.param([60, 50, 50, 50, 50, 61], [5, 4, 3, 2, 1, 0], id="warmer day is far away"),
        pytest.param([0, 0, 1_000_000_000, 0], [2, 1, 0, 0], id="zeros and large values"),
    ],
)
def test_edge_cases(temps, want):
    assert dailyTemperatures(temps) == want


def test_randomized_vs_brute_force():
    for _ in range(300):
        t = rand_list(rand_int(1, 40), 0, rand_int(1, 12))
        assert dailyTemperatures(t) == brute(t), f"temperatures={t}"


def test_large_input():
    # n-1 strictly decreasing days followed by one very hot day: every earlier day waits until
    # the end, so a forward scan does ~5*10^9 steps.
    n = 100_000
    t = [500_000 - i for i in range(n - 1)] + [1_000_000_000]
    want = [n - 1 - i for i in range(n)]
    with assert_fast(2.0):
        got = dailyTemperatures(t)
    assert got == want
