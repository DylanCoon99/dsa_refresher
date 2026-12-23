import pytest

from dsa_helpers import rand_int, rand_list
from stock_cooldown import maxProfit


# best(i) = best profit from days i.. when not holding and free to buy. Either skip day i, or buy on day i and
# sell on some later day j; the next purchase is then allowed from day j + 2. Exponential, fine for n <= 11.
def best(p, i):
    result = 0
    for b in range(i, len(p)):
        for s in range(b + 1, len(p)):
            result = max(result, p[s] - p[b] + best(p, s + 2))
    return result


def test_examples():
    assert maxProfit([1, 2, 3, 0, 2]) == 3
    assert maxProfit([1]) == 0
    assert maxProfit([5, 4, 3, 2, 1]) == 0


@pytest.mark.parametrize(
    "prices, expected",
    [
        ([7], 0),
        ([0], 0),
        ([9, 7, 5, 3], 0),
        ([1, 5], 4),
        ([5, 1], 0),
        ([3, 3, 3, 3], 0),
        ([1, 2, 3, 4, 5], 4),  # steadily rising: one long hold beats cooldown-limited trades
        ([1, 4, 2, 7], 6),  # the cooldown changes the plan
        ([2, 1, 4], 3),
        ([1, 2, 1, 2, 1, 2], 2),  # zigzag
    ],
    ids=[
        "single day",
        "single day, price 0",
        "decreasing prices",
        "two days, rising",
        "two days, falling",
        "flat prices",
        "steadily rising",
        "cooldown forces a skipped day",
        "buy on the second day",
        "zigzag",
    ],
)
def test_edge_cases(prices, expected):
    assert maxProfit(prices) == expected


def test_randomized_vs_brute_force():
    for _ in range(300):
        prices = rand_list(rand_int(1, 11), 0, 10)
        assert maxProfit(list(prices)) == best(prices, 0), f"maxProfit({prices})"
