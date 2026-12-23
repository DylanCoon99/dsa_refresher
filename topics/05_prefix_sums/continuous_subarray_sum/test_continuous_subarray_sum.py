import pytest

from continuous_subarray_sum import checkSubarraySum
from dsa_helpers import rand_int, rand_list, assert_fast


def brute(nums, k):
    for i in range(len(nums)):
        s = nums[i]
        for j in range(i + 1, len(nums)):
            s += nums[j]
            if s % k == 0:
                return True
    return False


def test_examples():
    assert checkSubarraySum([23, 2, 4, 6, 7], 6) is True
    assert checkSubarraySum([23, 2, 6, 4, 7], 6) is True
    assert checkSubarraySum([23, 2, 6, 4, 7], 13) is False


@pytest.mark.parametrize(
    "nums, k, want",
    [
        ([0], 1, False),
        ([6], 6, False),
        ([0], 5, False),
        ([0, 0], 1, True),
        ([0, 0], 7, True),
        ([5, 0, 0, 0], 3, True),
        ([1, 0], 2, False),
        ([0, 1], 2, False),
        ([1, 2], 1, True),
        ([3, 5, 7], 1, True),
        ([3, 3], 6, True),
        ([3, 4], 6, False),
        ([1, 2, 3], 6, True),
        ([1, 2, 3], 4, False),
        ([6, 1, 1], 6, False),
        ([1, 6, 1], 6, False),
        ([1, 2, 3], 100, False),
        ([4, 0, 0], 1_000_000_007, True),
        ([1_000_000_000, 1_000_000_000], 2_000_000_000, True),
        ([1_000_000_000, 1_000_000_000], 1_999_999_999, False),
    ],
    ids=[
        "single element 0, k=1",
        "single element 6, k=6",
        "single element 0, k=5",
        "two zeros, k=1",
        "two zeros, k=7",
        "zeros inside, k = 3",
        "a lone zero next to a non-multiple, zero last",
        "a lone zero next to a non-multiple, zero first",
        "k = 1, two elements",
        "k = 1, three elements",
        "exactly two elements, multiple",
        "exactly two elements, not a multiple",
        "the qualifying block is the whole array",
        "the whole array does not qualify",
        "a single multiple of k at the start does not qualify",
        "a single multiple of k in the middle does not qualify",
        "k larger than every possible sum",
        "a sum of 0 is a multiple of every k",
        "sums near 2^31: exact multiple",
        "sums near 2^31: one short of a multiple",
    ],
)
def test_edge_cases(nums, k, want):
    assert checkSubarraySum(nums, k) is want, f"nums={nums} k={k}"


def test_randomized():
    for _ in range(500):
        nums = rand_list(rand_int(1, 12), 0, 9)
        k = rand_int(1, 15)
        assert checkSubarraySum(nums, k) is brute(nums, k), f"nums={nums} k={k}"


def test_randomized_with_larger_k():
    for _ in range(300):
        nums = rand_list(rand_int(1, 10), 0, 100)
        k = rand_int(50, 1000)
        assert checkSubarraySum(nums, k) is brute(nums, k), f"nums={nums} k={k}"


def test_large_input():
    # k = 10^9 and every prefix sum stays far below it, so no block of length >= 2 qualifies and
    # an O(n^2) scan must try all ~5*10^9 blocks. The second case has the only qualifying block at
    # the very end, so even a scan that exits early still has to look at nearly every block.
    n = 100_000
    k = 1_000_000_000
    nums = [1] * n
    with assert_fast(2.0):
        first = checkSubarraySum(nums, k)
    assert first is False

    nums[n - 2] = k - 1  # [k-1, 1] at the end sums to exactly k
    with assert_fast(2.0):
        second = checkSubarraySum(nums, k)
    assert second is True
