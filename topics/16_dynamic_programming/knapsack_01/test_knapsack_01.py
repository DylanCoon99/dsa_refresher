import pytest

from dsa_helpers import assert_fast, rand_int, rand_list
from knapsack_01 import knapsackMemo, knapsackTab

both = pytest.mark.parametrize("fn", [knapsackMemo, knapsackTab], ids=["memo", "tab"])


# Try every subset by deciding item by item: skip it or (if it fits) take it. Exponential, tiny inputs only.
def brute(wt, val, cap, i=0):
    if i == len(wt):
        return 0
    best = brute(wt, val, cap, i + 1)
    if wt[i] <= cap:
        best = max(best, val[i] + brute(wt, val, cap - wt[i], i + 1))
    return best


@both
def test_examples(fn):
    assert fn([1, 3, 4, 5], [1, 4, 5, 7], 7) == 9
    assert fn([5], [10], 4) == 0
    assert fn([2, 2], [3, 4], 4) == 7


@both
@pytest.mark.parametrize(
    "weights, values, capacity, expected",
    [
        ([1, 2], [5, 6], 0, 0),  # capacity 0
        ([], [], 10, 0),  # no items
        ([10, 2], [100, 3], 5, 3),  # an item heavier than the capacity is skipped
        ([1, 2, 3], [10, 20, 30], 100, 60),  # every item fits
        ([3, 4], [5, 6], 7, 11),  # exact fit
        # Ratios 6, 5, 4: greedy takes the first two (weight 30, value 160) and the third no longer
        # fits; the best is the last two (weight 50, value 220).
        ([10, 20, 30], [60, 100, 120], 50, 220),
        ([1], [5], 10, 5),  # an item cannot be used twice
        ([1, 1], [0, 0], 5, 0),  # zero-value items
    ],
    ids=[
        "capacity 0",
        "no items",
        "heavy item skipped",
        "every item fits",
        "exact fit",
        "greedy by ratio is wrong",
        "no reuse",
        "zero-value items",
    ],
)
def test_edge_cases(fn, weights, values, capacity, expected):
    assert fn(weights, values, capacity) == expected


def test_randomized_vs_brute_force():
    for _ in range(250):
        n = rand_int(0, 15)
        wt, val = rand_list(n, 1, 12), rand_list(n, 0, 20)
        cap = rand_int(0, 40)
        expected = brute(wt, val, cap)
        for name, fn in (("memo", knapsackMemo), ("tab", knapsackTab)):
            assert fn(list(wt), list(val), cap) == expected, f"{name}: wt={wt} val={val} cap={cap}"


# 100 items with weight = value = 100..199 and capacity 10^4. With k items the reachable totals form an
# unbroken range [100k + k(k-1)/2, 199k - k(k-1)/2]; for k = 60 that is [7770, 10170], which contains 10^4,
# and a total above the capacity is not allowed, so the best value is exactly 10^4.
WT = list(range(100, 200))


def test_large_input_tab():
    with assert_fast(2.0):
        got = knapsackTab(WT, WT, 10000)
    assert got == 10000


def test_large_input_memo():
    # n = 100, so a recursive memo is 100 calls deep.
    with assert_fast(2.0):
        got = knapsackMemo(WT, WT, 10000)
    assert got == 10000
