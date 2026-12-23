from itertools import permutations

import pytest

from largest_number import largestNumber
from dsa_helpers import rand_int, rand_list


# Try every ordering, keep the lexicographically largest concatenation. All concatenations have
# the same length, so lexicographic order is numeric order.
def brute(nums):
    best = max("".join(map(str, p)) for p in permutations(nums))
    return "0" if best.strip("0") == "" else best


def test_examples():
    assert largestNumber([10, 2]) == "210"
    assert largestNumber([3, 30, 34, 5, 9]) == "9534330"
    assert largestNumber([0, 0]) == "0"


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([0], "0"),
        ([0, 0, 0, 0], "0"),
        ([1_000_000_000], "1000000000"),
        ([0, 1, 0], "100"),
        ([10, 0], "100"),
        ([34, 3, 30], "34330"),
        ([824, 8247], "8248247"),
        ([121, 12], "12121"),
        ([5, 5, 5], "555"),
        ([999_999_999, 1_000_000_000, 99], "999999999991000000000"),
    ],
    ids=[
        "single zero",
        "all zeros",
        "single number",
        "zeros mixed with others: 0 1 0",
        "zeros mixed with others: 10 0",
        "prefix: 34 3 30",
        "prefix: 824 8247",
        "prefix: 121 12",
        "equal numbers",
        "large values",
    ],
)
def test_edge_cases(nums, expected):
    assert largestNumber(nums) == expected


def test_randomized_vs_brute_force_all_permutations():
    for _ in range(300):
        # Small values (0..120) so prefixes, repeats and zeros show up often.
        nums = rand_list(rand_int(1, 6), 0, 120)
        assert largestNumber(nums) == brute(nums), f"nums={nums}"
