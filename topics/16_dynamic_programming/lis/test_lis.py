import pytest

from dsa_helpers import assert_fast, rand_int, rand_list
from lis import lengthOfLIS


# O(n^2) DP: length[i] = longest strictly increasing subsequence ending at i.
def brute(v):
    length = [1] * len(v)
    best = 0
    for i in range(len(v)):
        for j in range(i):
            if v[j] < v[i]:
                length[i] = max(length[i], length[j] + 1)
        best = max(best, length[i])
    return best


def test_examples():
    assert lengthOfLIS([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert lengthOfLIS([0, 1, 0, 3, 2, 3]) == 4
    assert lengthOfLIS([7, 7, 7, 7]) == 1


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([5], 1),
        ([7, 7, 7], 1),  # duplicates do not count: strictly increasing
        ([1, 2, 2, 3], 3),
        ([2, 2, 3, 3, 4, 4], 3),
        ([9, 7, 5, 3, 1], 1),
        ([1, 2, 3, 4, 5], 5),
        ([-3, -1, -2, 0, -5, 4], 4),
        ([-10000, 10000], 2),
        ([4, 5, 6, 1, 2, 3, 4, 5], 5),  # the longest run is not the one starting first
    ],
    ids=[
        "single element",
        "all equal",
        "one duplicate pair",
        "paired duplicates",
        "strictly decreasing",
        "strictly increasing",
        "negative values",
        "extreme values",
        "longest run starts later",
    ],
)
def test_edge_cases(nums, expected):
    assert lengthOfLIS(nums) == expected


def test_randomized_vs_o_n_squared_brute_force():
    for _ in range(400):
        v = rand_list(rand_int(1, 40), -10, 10)  # narrow range: many duplicates
        assert lengthOfLIS(list(v)) == brute(v), f"lengthOfLIS({v})"


N = 100_000


def test_large_input_repeating_ramp():
    # Repeating ramp 0..999: strictly increasing needs distinct values, so the answer is 1000.
    v = [i % 1000 for i in range(N)]
    with assert_fast(2.0):
        got = lengthOfLIS(v)
    assert got == 1000


def test_large_input_fully_increasing():
    v = [i - 50_000 for i in range(N)]
    with assert_fast(2.0):
        got = lengthOfLIS(v)
    assert got == N
