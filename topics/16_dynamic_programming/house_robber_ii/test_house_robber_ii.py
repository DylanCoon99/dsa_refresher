import pytest

from dsa_helpers import rand_int, rand_list
from house_robber_ii import rob


# Every subset of houses; house i is a neighbour of (i + 1) % n. A single house has no neighbour.
def brute(v):
    n = len(v)
    best = 0
    for mask in range(1 << n):
        if n > 1 and any((mask >> i & 1) and (mask >> ((i + 1) % n) & 1) for i in range(n)):
            continue
        best = max(best, sum(v[i] for i in range(n) if mask >> i & 1))
    return best


def test_examples():
    assert rob([2, 3, 2]) == 3
    assert rob([1, 2, 3, 1]) == 4
    assert rob([4, 4, 4]) == 4


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([0], 0),
        ([9], 9),
        ([3, 8], 8),
        ([8, 3], 8),
        ([5, 5, 5], 5),
        ([1, 10, 1, 1], 11),
        ([10, 1, 1, 1, 1], 11),
        ([1, 1, 1, 1, 10], 11),
        ([7, 1, 1, 7], 8),
        ([0, 0, 0], 0),
    ],
    ids=[
        "single house zero",
        "single house",
        "two houses are neighbours, larger last",
        "two houses are neighbours, larger first",
        "three equal houses",
        "best set uses neither end",
        "best set uses the first house",
        "best set uses the last house",
        "the line answer would use both ends",
        "all zeros",
    ],
)
def test_edge_cases(nums, expected):
    assert rob(nums) == expected


def test_randomized_vs_brute_force():
    for _ in range(300):
        v = rand_list(rand_int(1, 14), 0, 30)
        assert rob(list(v)) == brute(v), f"rob({v})"
