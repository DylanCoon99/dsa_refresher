import pytest

from quickselect import quickselect
from dsa_helpers import rand_int, rand_list, assert_fast

INT_MIN, INT_MAX = -(2**31), 2**31 - 1


# Run quickselect on a copy (it may reorder its argument) and compare with the sorted list.
def check_select(nums, k):
    expected = sorted(nums)
    assert 0 <= k < len(nums)
    got = quickselect(list(nums), k)
    assert got == expected[k], f"nums={nums}, k={k}: expected {expected[k]}, got {got}"


def test_examples():
    assert quickselect([7, 1, 5, 3], 0) == 1
    assert quickselect([7, 1, 5, 3], 3) == 7
    assert quickselect([2, 2, 9, 2, 5], 2) == 2


def test_single_element():
    check_select([5], 0)


def test_k_zero_is_minimum():
    check_select([9, 4, 8, 1, 6], 0)


def test_k_n_minus_1_is_maximum():
    check_select([9, 4, 8, 1, 6], 4)


@pytest.mark.parametrize("k", range(6))
def test_every_k_on_a_small_list(k):
    check_select([3, 1, 4, 1, 5, 9], k)


@pytest.mark.parametrize(
    "nums, k",
    [
        ([4, 4, 4, 4], 0),
        ([4, 4, 4, 4], 3),
        ([1, 2, 2, 2, 3, 3], 2),
        ([1, 2, 2, 2, 3, 3], 4),
        ([5, 1, 5, 1, 5, 1], 3),
    ],
)
def test_duplicates(nums, k):
    check_select(nums, k)


@pytest.mark.parametrize("nums", [[1, 2, 3, 4, 5, 6, 7], [7, 6, 5, 4, 3, 2, 1]], ids=["sorted", "reversed"])
def test_sorted_and_reversed(nums):
    check_select(nums, 3)


@pytest.mark.parametrize("k", [0, 2, 4])
def test_int_min_and_int_max(k):
    check_select([INT_MAX, INT_MIN, 0, INT_MAX, INT_MIN], k)


def test_randomized_vs_sort():
    for _ in range(500):
        nums = rand_list(rand_int(1, 40), -15, 15)
        check_select(nums, rand_int(0, len(nums) - 1))


def test_large_input():
    # 1,000,000 equal keys: a two-way partition that sends all equal keys to one side removes one
    # element per pass (~5*10^11 steps in total). Three-way partitioning finishes in one pass.
    nums = [7] * 1_000_000
    with assert_fast(2.0):
        got = quickselect(nums, len(nums) // 2)
    assert got == 7
