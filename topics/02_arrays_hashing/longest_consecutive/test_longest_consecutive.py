import pytest

from longest_consecutive import longestConsecutive
from dsa_helpers import rng, rand_int, rand_list, assert_fast

INT_MIN = -(2**31)
INT_MAX = 2**31 - 1


def test_examples():
    assert longestConsecutive([100, 4, 200, 1, 3, 2]) == 4
    assert longestConsecutive([1, 2, 2, 3]) == 3
    assert longestConsecutive([]) == 0


@pytest.mark.parametrize(
    "nums, want",
    [
        ([], 0),
        ([42], 1),
        ([5, 5, 5], 1),
        ([1, 2, 2, 3], 3),
        ([-2, 1, 0, -1, 5], 4),
        ([10, 20, 30], 1),
        ([INT_MAX, INT_MAX - 1], 2),
        ([INT_MAX, 7, INT_MAX - 1, INT_MAX - 2], 3),
        ([INT_MIN + 1, INT_MIN, 0], 2),
        ([INT_MIN, INT_MAX], 1),
        ([1, 2, 10, 11, 12, 13], 4),
    ],
    ids=[
        "empty",
        "single element",
        "all equal",
        "duplicates inside a run",
        "a run crossing zero",
        "no two values adjacent",
        "INT_MAX next to INT_MAX - 1",
        "INT_MAX run of three amid other values",
        "INT_MIN next to INT_MIN + 1",
        "INT_MIN and INT_MAX far apart",
        "two runs, the longer one is later",
    ],
)
def test_edge_cases(nums, want):
    assert longestConsecutive(nums) == want


def test_randomized():
    for _ in range(400):
        nums = rand_list(rand_int(0, 20), -15, 15)
        # Sort + dedupe, then scan for the longest run of +1 steps.
        s = sorted(set(nums))
        best = cur = 0
        for i, x in enumerate(s):
            cur = cur + 1 if i > 0 and x == s[i - 1] + 1 else 1
            best = max(best, cur)
        assert longestConsecutive(nums) == best, f"nums={nums}"


def test_large_input():
    # One shuffled run of 10^5 values. Walking upward from every element (no start-of-run check)
    # does ~5*10^9 set lookups.
    n = 100_000
    nums = list(range(-50_000, -50_000 + n))
    rng().shuffle(nums)
    with assert_fast(2.0):
        got = longestConsecutive(nums)
    assert got == n
