import pytest

from coin_change_ii import change
from dsa_helpers import rand_int, rng


# Count combinations by deciding, coin by coin, how many copies to use. Obviously correct; exponential.
def brute(amount, coins, i=0):
    if amount == 0:
        return 1
    if i == len(coins):
        return 0
    total = 0
    used = 0
    while used * coins[i] <= amount:
        total += brute(amount - used * coins[i], coins, i + 1)
        used += 1
    return total


def test_examples():
    assert change(5, [1, 2, 5]) == 4
    assert change(3, [2]) == 0
    assert change(3, [1, 2]) == 2


@pytest.mark.parametrize(
    "amount, coins, expected",
    [
        (0, [1, 2], 1),
        (0, [7], 1),
        (7, [2, 4], 0),
        (3, [5, 10], 0),
        (3, [1, 2], 2),
        (3, [2, 1], 2),
        (4, [1, 2, 3], 4),
        (10, [10], 1),
        (10, [5], 1),
        (10, [3], 0),
        (4, [1, 100], 1),
        (50, list(range(1, 11)), 62740),
    ],
    ids=[
        "amount 0",
        "amount 0, single coin",
        "no way, even coins",
        "no way, coins too big",
        "order of coins 1",
        "order of coins 2",
        "no duplicate orderings",
        "single coin equal to amount",
        "single coin dividing amount",
        "single coin not dividing amount",
        "coin larger than amount is ignored",
        "1..10 into 50",
    ],
)
def test_edge_cases(amount, coins, expected):
    assert change(amount, coins) == expected


def test_coin_order_does_not_matter():
    assert change(10, [5, 2, 1]) == change(10, [1, 2, 5])


def test_even_coins_cannot_make_an_odd_amount():
    # Even coins 2, 4, ..., 40: the table entries for even sums get huge, but the odd amount 999 has no
    # combination, so the answer is 0.
    evens = list(range(2, 41, 2))
    assert change(999, evens) == 0
    # Adding a coin of 999 gives exactly one combination (that coin alone).
    assert change(999, evens + [999]) == 1


def test_randomized_vs_brute_force():
    for _ in range(300):
        pool = rng().sample(range(1, 11), rand_int(1, 4))
        amount = rand_int(0, 25)
        assert change(amount, list(pool)) == brute(amount, pool), f"amount {amount} coins {pool}"
