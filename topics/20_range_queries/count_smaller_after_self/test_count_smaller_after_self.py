import pytest

from count_smaller_after_self import countSmaller
from dsa_helpers import rand_int, rand_list, assert_fast

INT_MIN = -(2**31)
INT_MAX = 2**31 - 1


def brute(nums):
    return [sum(1 for j in range(i + 1, len(nums)) if nums[j] < nums[i]) for i in range(len(nums))]


def test_examples():
    assert countSmaller([5, 2, 6, 1]) == [2, 1, 1, 0]
    assert countSmaller([-1]) == [0]
    assert countSmaller([-1, -1]) == [0, 0]


@pytest.mark.parametrize(
    "nums, want",
    [
        ([3, 3, 3, 3], [0, 0, 0, 0]),
        ([2, 1, 2, 1], [2, 0, 1, 0]),
        ([-1, -3, -2, 0, -5], [3, 1, 1, 1, 0]),
        ([4, 3, 2, 1], [3, 2, 1, 0]),
        ([1, 2, 3, 4], [0, 0, 0, 0]),
        ([INT_MAX, INT_MIN, 0, INT_MIN, INT_MAX], [3, 0, 1, 0, 0]),
        ([INT_MAX, INT_MIN], [1, 0]),
    ],
    ids=[
        "equal values are not smaller",
        "equal values, mixed",
        "negatives",
        "strictly decreasing",
        "strictly increasing",
        "INT_MIN and INT_MAX, five values",
        "INT_MAX then INT_MIN",
    ],
)
def test_edge_cases(nums, want):
    assert countSmaller(list(nums)) == want


def test_randomized_vs_brute_force():
    for trial in range(300):
        n = rand_int(1, 40)
        if trial % 3 == 0:
            nums = rand_list(n, -5, 5)  # many ties
        elif trial % 3 == 1:
            nums = rand_list(n, -1_000_000, 1_000_000)
        else:
            nums = [INT_MIN if x == 0 else INT_MAX if x == 1 else x for x in rand_list(n, 0, 3)]
        assert countSmaller(list(nums)) == brute(nums), f"nums={nums}"


def test_large_input():
    # Strictly decreasing values spread across the whole int range: a[i] = INT_MAX - 42949 * i,
    # so counts[i] = n - 1 - i. That is also the worst case for the O(n^2) scan (~5*10^9 comparisons),
    # and the spread forces coordinate compression.
    n = 100_000
    nums = [INT_MAX - 42949 * i for i in range(n)]
    want = [n - 1 - i for i in range(n)]
    with assert_fast(2.0):
        got = countSmaller(nums)
    assert len(got) == n
    assert got == want
