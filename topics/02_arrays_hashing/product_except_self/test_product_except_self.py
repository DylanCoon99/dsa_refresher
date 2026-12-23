import pytest

from product_except_self import productExceptSelf
from dsa_helpers import rand_int, rand_list, assert_fast


def test_examples():
    assert productExceptSelf([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert productExceptSelf([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    assert productExceptSelf([5, 2]) == [2, 5]


@pytest.mark.parametrize(
    "nums, want",
    [
        ([2, 0, 3], [0, 6, 0]),
        ([0, 4, 0, 5], [0, 0, 0, 0]),
        ([-2, -3, 4], [-12, -8, 6]),
        ([0, 7], [7, 0]),
        ([-4, 3], [3, -4]),
        ([1, 1, 1], [1, 1, 1]),
    ],
    ids=[
        "one zero",
        "two zeros: everything is 0",
        "negatives",
        "n = 2 with a zero",
        "n = 2 with a negative",
        "all ones",
    ],
)
def test_edge_cases(nums, want):
    assert productExceptSelf(nums) == want


def test_randomized():
    # n <= 6 keeps every product within 30^6 = 7.29e8 < 2^31, matching the contract.
    for _ in range(400):
        nums = rand_list(rand_int(2, 6), -30, 30)
        want = []
        for i in range(len(nums)):
            p = 1
            for j, x in enumerate(nums):
                if j != i:
                    p *= x
            want.append(p)
        assert productExceptSelf(nums) == want, f"nums={nums}"


def test_large_input():
    # 10^5 values of +-1: every product is +-1, but an O(n^2) recomputation does ~10^10 multiplies.
    n = 100_000
    nums = [rand_int(0, 1) * 2 - 1 for _ in range(n)]
    total = 1
    for x in nums:
        total *= x
    want = [total * x for x in nums]  # total / x with x = +-1
    with assert_fast(2.0):
        got = productExceptSelf(nums)
    assert got == want
