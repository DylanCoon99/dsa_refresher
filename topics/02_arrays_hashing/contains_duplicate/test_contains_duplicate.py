import pytest

from contains_duplicate import containsDuplicate
from dsa_helpers import rng, rand_int, rand_list, assert_fast

INT_MIN = -(2**31)
INT_MAX = 2**31 - 1


def test_examples():
    assert containsDuplicate([1, 2, 3, 1]) is True
    assert containsDuplicate([1, 2, 3, 4]) is False
    assert containsDuplicate([7]) is False


@pytest.mark.parametrize(
    "nums, want",
    [
        ([0], False),
        ([INT_MIN, INT_MAX], False),
        ([INT_MIN, INT_MAX, 0, INT_MAX], True),
        ([5, 1, 2, 3, 4, 5], True),
        ([4, 4, 4, 4], True),
        ([-1, -2, -3], False),
        ([-1, -2, -1], True),
    ],
    ids=[
        "single element",
        "INT_MIN and INT_MAX together, distinct",
        "INT_MIN and INT_MAX with a repeated INT_MAX",
        "duplicate at the far ends",
        "all equal",
        "negatives, distinct",
        "negatives, repeated",
    ],
)
def test_edge_cases(nums, want):
    assert containsDuplicate(nums) is want


def test_randomized():
    for _ in range(300):
        nums = rand_list(rand_int(1, 30), -40, 40)
        want = any(nums[i] == nums[j] for i in range(len(nums)) for j in range(i + 1, len(nums)))
        assert containsDuplicate(nums) is want, f"nums={nums}"


def test_large_input():
    # 10^5 distinct values: an O(n^2) pair scan does ~5*10^9 comparisons.
    n = 100_000
    nums = [k * 7 - 300_000 for k in range(n)]
    rng().shuffle(nums)
    with assert_fast(2.0):
        got = containsDuplicate(nums)
    assert got is False
