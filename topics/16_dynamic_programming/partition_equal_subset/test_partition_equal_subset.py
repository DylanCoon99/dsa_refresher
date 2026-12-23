import pytest

from dsa_helpers import assert_fast, rand_int, rand_list
from partition_equal_subset import canPartition


# Try every subset: does one of them sum to exactly half of the total?
def brute(v):
    n = len(v)
    total = sum(v)
    for mask in range(1 << n):
        if 2 * sum(v[i] for i in range(n) if mask >> i & 1) == total:
            return True
    return False


def test_examples():
    assert canPartition([1, 5, 11, 5]) is True
    assert canPartition([1, 2, 3, 5]) is False
    assert canPartition([4]) is False


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([1, 2, 4], False),  # odd total
        ([3], False),
        ([2], False),  # a single element
        ([100], False),
        ([7, 7], True),  # two equal elements
        ([3, 5], False),  # two different elements
        ([2, 2, 2, 8], False),  # even total but no half-sum subset
        ([1, 1, 6], False),
        ([6, 1, 1, 1, 1, 1, 1], True),  # a big number balanced by many small ones
        ([3, 3, 3, 3], True),
        ([3, 3, 3], False),
    ],
    ids=[
        "odd total",
        "odd single",
        "single element 2",
        "single element 100",
        "two equal",
        "two different",
        "even total, no half 1",
        "even total, no half 2",
        "big number balanced by small ones",
        "all equal, even count",
        "all equal, odd count",
    ],
)
def test_edge_cases(nums, expected):
    assert canPartition(nums) is expected


def test_randomized_vs_brute_force():
    for _ in range(400):
        v = rand_list(rand_int(1, 14), 1, 20)
        assert canPartition(list(v)) is brute(v), f"canPartition({v})"


def test_large_input():
    # 199 copies of 100 and one 2: the total 19902 is even, but its half 9951 is odd and every number
    # except the 2 is a multiple of 100 (so every subset sum is even), so the answer is false. Enumerating
    # 2^200 subsets cannot finish.
    bad = [100] * 199 + [2]
    with assert_fast(2.0):
        got = canPartition(bad)
    assert got is False
    # The values 1..100 twice: the total is 10100 and one full copy of 1..100 sums to the half, 5050.
    good = list(range(1, 101)) * 2
    with assert_fast(2.0):
        got = canPartition(good)
    assert got is True
