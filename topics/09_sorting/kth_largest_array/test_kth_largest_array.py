import pytest

from kth_largest_array import findKthLargest
from dsa_helpers import rand_int, rand_list, assert_fast

INT_MIN, INT_MAX = -(2**31), 2**31 - 1


# Run on a copy (the function may reorder its argument) and compare with a descending sort.
def check_kth(nums, k):
    desc = sorted(nums, reverse=True)
    assert 1 <= k <= len(nums)
    got = findKthLargest(list(nums), k)
    assert got == desc[k - 1], f"nums={nums}, k={k}: expected {desc[k - 1]}, got {got}"


def test_examples():
    assert findKthLargest([3, 2, 1, 5, 6, 4], 2) == 5
    assert findKthLargest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
    assert findKthLargest([7], 1) == 7


def test_k_1_is_maximum():
    check_kth([3, 9, 2, 9, 1], 1)


def test_k_n_is_minimum():
    check_kth([3, 9, 2, 9, 1], 5)


@pytest.mark.parametrize(
    "nums, k",
    [
        ([5, 5, 4], 2),
        ([5, 5, 4], 3),
        ([2, 2, 2, 2], 3),
        ([1, 2, 2, 3, 3, 3], 4),
    ],
)
def test_duplicates(nums, k):
    check_kth(nums, k)


def test_negatives():
    check_kth([-1, -5, 0, -3, 2], 3)


@pytest.mark.parametrize("k", [1, 3, 5])
def test_int_min_and_int_max(k):
    check_kth([INT_MIN, INT_MAX, 0, INT_MIN, INT_MAX], k)


@pytest.mark.parametrize(
    "nums, k", [([1, 2, 3, 4, 5, 6], 2), ([6, 5, 4, 3, 2, 1], 5)], ids=["sorted", "reversed"]
)
def test_sorted_and_reversed(nums, k):
    check_kth(nums, k)


def test_randomized_vs_sort():
    for _ in range(300):
        nums = rand_list(rand_int(1, 40), -15, 15)
        check_kth(nums, rand_int(1, len(nums)))


def test_large_input():
    # 1,000,000 equal keys: a quickselect whose partition sends equal keys to one side removes one
    # element per pass (~5*10^11 steps). The all-equal answer (5) also differs from the stub's default.
    nums = [5] * 1_000_000
    with assert_fast(2.0):
        got = findKthLargest(nums, 500_000)
    assert got == 5
