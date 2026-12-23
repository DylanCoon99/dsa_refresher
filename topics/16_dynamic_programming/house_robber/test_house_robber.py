import pytest

from dsa_helpers import rand_int, rand_list
from house_robber import rob


# Try every subset of houses and keep the best one that has no two neighbours.
def brute(v):
    n = len(v)
    best = 0
    for mask in range(1 << n):
        if mask & (mask >> 1):  # two adjacent bits set
            continue
        best = max(best, sum(v[i] for i in range(n) if mask >> i & 1))
    return best


def test_examples():
    assert rob([1, 2, 3, 1]) == 4
    assert rob([2, 7, 9, 3, 1]) == 12
    assert rob([5]) == 5


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([0], 0),
        ([42], 42),
        ([3, 9], 9),
        ([9, 3], 9),
        ([4, 4], 4),
        ([5, 1, 5, 1, 5], 15),
        ([1, 5, 1, 5, 1, 5], 15),
        ([6, 1, 1, 6], 12),  # skipping two in a row is sometimes best
        ([0, 0, 0, 0], 0),
        ([2, 100, 2], 100),
    ],
    ids=[
        "single house zero",
        "single house",
        "two houses, larger last",
        "two houses, larger first",
        "two equal houses",
        "alternating, odd length",
        "alternating, even length",
        "skip two in a row",
        "all zeros",
        "big middle house",
    ],
)
def test_edge_cases(nums, expected):
    assert rob(nums) == expected


def test_randomized_vs_brute_force():
    for _ in range(300):
        v = rand_list(rand_int(1, 15), 0, 30)
        assert rob(list(v)) == brute(v), f"rob({v})"
