import pytest

from partition_pivot import partitionAround
from dsa_helpers import rand_int, rand_list


# Property check: multiset preserved, prefix < pivot, suffix >= pivot, count correct.
def check_partition(original, pivot):
    nums = list(original)
    expected_count = sum(1 for v in original if v < pivot)
    k = partitionAround(nums, pivot)
    assert len(nums) == len(original), "the list must keep its length"
    assert k == expected_count, f"expected {expected_count} values < {pivot}, got k={k}"
    for i, v in enumerate(nums):
        if i < k:
            assert v < pivot, f"nums[{i}]={v} should be < {pivot}; list is {nums}"
        else:
            assert v >= pivot, f"nums[{i}]={v} should be >= {pivot}; list is {nums}"
    assert sorted(nums) == sorted(original), f"values changed: {nums} vs {original}"


@pytest.mark.parametrize(
    "nums, pivot",
    [
        ([3, 8, 1, 9, 2], 5),
        ([4, 4, 4], 4),
        ([1, 2, 3], 10),
    ],
    ids=["mixed", "all equal to pivot", "all below pivot"],
)
def test_examples(nums, pivot):
    check_partition(nums, pivot)


@pytest.mark.parametrize(
    "nums, pivot",
    [
        ([], 3),
        ([1], 3),
        ([9], 3),
        ([5, 7, 6, 9, 8], 1),
        ([5, 7, 6, 9, 8], 100),
        ([9, 1, 8, 2, 7, 3], 5),
        ([5, 1, 5, 9, 5, 2], 5),
        ([1, 2, 3, 7, 8, 9], 5),
        ([9, 8, 7, 3, 2, 1], 5),
        ([-1_000_000_000, 1_000_000_000, 0, -5, 5], 0),
    ],
    ids=[
        "empty",
        "single element below",
        "single element above",
        "pivot smaller than every value",
        "pivot larger than every value",
        "pivot absent from the list",
        "pivot present several times",
        "already partitioned",
        "reverse partitioned",
        "negatives and extremes",
    ],
)
def test_edge_cases(nums, pivot):
    check_partition(nums, pivot)


def test_randomized():
    for _ in range(500):
        nums = rand_list(rand_int(0, 30), -15, 15)
        check_partition(nums, rand_int(-17, 17))
