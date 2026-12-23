import pytest

from coin_change import coinChangeMemo, coinChangeTab
from dsa_helpers import assert_fast, rand_int, rng

both = pytest.mark.parametrize("fn", [coinChangeMemo, coinChangeTab], ids=["memo", "tab"])


# Plain recursion with no cache: obviously correct, exponential, fine for tiny amounts.
def brute(coins, amount):
    if amount == 0:
        return 0
    best = -1
    for c in coins:
        if c > amount:
            continue
        sub = brute(coins, amount - c)
        if sub >= 0 and (best < 0 or sub + 1 < best):
            best = sub + 1
    return best


@both
def test_examples(fn):
    assert fn([1, 2, 5], 11) == 3
    assert fn([2], 3) == -1
    assert fn([1, 3, 4], 6) == 2


@both
@pytest.mark.parametrize(
    "coins, amount, expected",
    [
        ([1, 2, 5], 0, 0),
        ([7], 0, 0),
        ([2, 4], 7, -1),
        ([5, 10], 3, -1),
        ([1, 3, 4], 6, 2),  # greedy fails
        ([1, 5, 6, 9], 11, 2),  # 5 + 6; greedy 9 + 1 + 1 uses 3
        ([100, 1], 3, 3),  # a coin larger than the amount is ignored
        ([100, 2], 4, 2),
        ([3, 7, 11], 7, 1),  # amount equal to one coin
        ([5, 1, 2], 11, 3),  # coin order does not matter
        ([1], 37, 37),  # single coin 1
    ],
    ids=[
        "amount 0",
        "amount 0, single coin",
        "impossible, even coins",
        "impossible, coins too big",
        "greedy fails 1",
        "greedy fails 2",
        "coin larger than amount 1",
        "coin larger than amount 2",
        "amount equals one coin",
        "unsorted coins",
        "single coin 1",
    ],
)
def test_edge_cases(fn, coins, amount, expected):
    assert fn(coins, amount) == expected


def test_randomized_vs_brute_force():
    for _ in range(250):
        pool = rng().sample(range(1, 13), rand_int(1, 4))
        amount = rand_int(0, 20)
        expected = brute(pool, amount)
        for name, fn in (("memo", coinChangeMemo), ("tab", coinChangeTab)):
            assert fn(list(pool), amount) == expected, f"{name}: coins={pool} amount={amount}"


def test_large_input_tab():
    # {1,2,5}: the best is as many 5s as fit. 10000 = 2000 * 5.
    with assert_fast(2.0):
        got = coinChangeTab([1, 2, 5], 10000)
    assert got == 2000
    # Only even coins: an odd amount is unreachable, but every smaller state still has to be explored.
    with assert_fast(2.0):
        got = coinChangeTab([2, 4, 6], 9999)
    assert got == -1


def test_large_input_memo():
    # Smaller than the Tab sizes: even a memo that uses two Python frames per level stays under the recursion limit.
    with assert_fast(2.0):
        got = coinChangeMemo([1, 2, 5], 450)
    assert got == 90
    with assert_fast(2.0):
        got = coinChangeMemo([2, 4, 6], 449)
    assert got == -1
