import random

import pytest

from best_time_stock import maxProfit
from dsa_helpers import rand_int, rand_list, assert_fast


def brute(p):
    best = 0
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            best = max(best, p[j] - p[i])
    return best


def test_examples():
    assert maxProfit([7, 1, 5, 3, 6, 4]) == 5
    assert maxProfit([7, 6, 4, 3, 1]) == 0
    assert maxProfit([2, 4, 1]) == 2


@pytest.mark.parametrize(
    "prices, want",
    [
        ([5], 0),
        ([9, 8, 7, 6, 5, 4, 3], 0),
        ([3, 3, 3, 3], 0),
        ([1, 2], 1),
        ([2, 1], 0),
        ([10, 11, 1], 1),
        ([5, 10, 1, 4], 5),
        ([0, 10_000], 10_000),
    ],
    ids=[
        "single day",
        "strictly decreasing",
        "all equal",
        "two days up",
        "two days down",
        "lowest price comes after the highest",
        "best trade does not use the global minimum",
        "zero price and the maximum price",
    ],
)
def test_edge_cases(prices, want):
    assert maxProfit(prices) == want


def test_randomized():
    for _ in range(300):
        p = rand_list(rand_int(1, 30), 0, 40)
        assert maxProfit(p) == brute(p), f"prices={p}"


def test_large_input():
    # 10^5 prices in [1, 9999], with a price of 0 on day 20000 and 10000 on day 80000.
    # The best trade is exactly that pair; checking all pairs is ~5*10^9 steps.
    n = 100_000
    gen = random.Random(31337)
    p = [gen.randint(1, 9999) for _ in range(n)]
    p[20_000] = 0
    p[80_000] = 10_000
    with assert_fast(2.0):
        got = maxProfit(p)
    assert got == 10_000
