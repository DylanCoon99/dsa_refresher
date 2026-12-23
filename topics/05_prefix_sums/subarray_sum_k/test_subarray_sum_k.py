import pytest

from subarray_sum_k import subarraySum
from dsa_helpers import rand_int, rand_list


def brute(nums, k):
    count = 0
    for i in range(len(nums)):
        s = 0
        for j in range(i, len(nums)):
            s += nums[j]
            if s == k:
                count += 1
    return count


def test_examples():
    assert subarraySum([1, 1, 1], 2) == 2
    assert subarraySum([1, 2, 3], 3) == 2
    assert subarraySum([1, -1, 0], 0) == 3


@pytest.mark.parametrize(
    "nums, k, want",
    [
        ([5], 5, 1),
        ([5], 4, 0),
        ([-5], -5, 1),
        ([0, 0, 0], 0, 6),
        ([0], 0, 1),
        ([0, 0, 0, 0], 0, 10),
        ([0, 0, 3, 0], 3, 6),
        ([-1, -1, 1], 0, 1),
        ([3, 4, 7, 2, -3, 1, 4, 2], 7, 4),
        ([-1, -2, -3], -3, 2),
        ([1, -2, 1, -2], -1, 3),
        ([2, 3, 4], 5, 1),
        ([7, 1, 1], 7, 1),
        ([1, 2, 3], 6, 1),
        ([1, 2, 3], 100, 0),
        ([1, -1, 1, -1], 0, 4),
    ],
    ids=[
        "single element, match",
        "single element, no match",
        "single negative element, match",
        "k = 0, all zeros counts every subarray (n=3)",
        "k = 0, single zero",
        "k = 0, all zeros counts every subarray (n=4)",
        "zeros with nonzero k",
        "negative numbers, k = 0",
        "negative numbers mixed in",
        "negative numbers, negative k",
        "negative k",
        "subarray starting at index 0 (needs the empty prefix), middle split",
        "subarray starting at index 0 (needs the empty prefix), single element",
        "whole array is the only match",
        "no match",
        "overlapping matches are all counted",
    ],
)
def test_edge_cases(nums, k, want):
    assert subarraySum(nums, k) == want


def test_randomized():
    for _ in range(400):
        nums = rand_list(rand_int(1, 30), -5, 5)
        k = rand_int(-8, 8)
        assert subarraySum(nums, k) == brute(nums, k), f"nums={nums} k={k}"


def test_randomized_zero_heavy():
    for _ in range(200):
        nums = rand_list(rand_int(1, 30), -1, 1)
        k = rand_int(-2, 2)
        assert subarraySum(nums, k) == brute(nums, k), f"nums={nums} k={k}"


def test_randomized_at_the_maximum_constraint_values():
    for _ in range(50):
        nums = rand_list(rand_int(1, 60), -1000, 1000)
        k = rand_int(-3000, 3000)
        assert subarraySum(nums, k) == brute(nums, k), f"nums={nums} k={k}"
