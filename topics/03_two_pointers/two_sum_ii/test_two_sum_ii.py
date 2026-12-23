import pytest

from two_sum_ii import twoSum
from dsa_helpers import rand_int, rand_list, assert_fast


def test_examples():
    assert twoSum([2, 7, 11, 15], 9) == [1, 2]
    assert twoSum([1, 1, 3], 2) == [1, 2]
    assert twoSum([-5, -1, 0, 4], -1) == [1, 4]


@pytest.mark.parametrize(
    "numbers, target, want",
    [
        ([3, 5], 8, [1, 2]),
        ([-9, -6, -4, 1, 8], -10, [2, 3]),
        ([-7, -2, 3, 7, 10], 0, [1, 4]),
        ([1, 1, 3], 2, [1, 2]),
        ([1, 4, 4, 9], 8, [2, 3]),
        ([1, 3, 4, 6, 8, 11], 12, [1, 6]),
        ([1, 2, 10, 20, 30], 3, [1, 2]),
        ([1, 2, 10, 20, 30], 50, [4, 5]),
        ([-1_000_000_000, 0, 1_000_000_000], 0, [1, 3]),
        ([-1_000_000_000, -3, 5, 1_000_000_000, 1_000_000_000], 2_000_000_000, [4, 5]),
    ],
    ids=[
        "minimum size",
        "negatives",
        "negative and positive cancel",
        "duplicates",
        "duplicate pair in the middle",
        "answer at the two ends",
        "answer at the start",
        "answer at the end",
        "extreme values",
        "both extremes sum",
    ],
)
def test_edge_cases(numbers, target, want):
    assert twoSum(numbers, target) == want


def test_randomized():
    made = 0
    while made < 300:
        v = sorted(rand_list(rand_int(2, 25), -30, 30))
        n = len(v)
        target = rand_int(-60, 60)
        # The problem promises exactly one pair; skip inputs with zero or several.
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n) if v[i] + v[j] == target]
        if len(pairs) != 1:
            continue
        made += 1
        i, j = pairs[0]
        assert twoSum(v, target) == [i + 1, j + 1], f"numbers={v}, target={target}"


def test_large_input():
    # Multiples of 4, except the two middle positions hold 4m-3 and 4m+1 (still sorted).
    # Their sum is 8m-2 (= 2 mod 4); no other pair can reach it, so the answer is unique
    # and an O(n^2) pair scan does ~4.5*10^10 checks.
    n = 300_000
    m = n // 2
    v = [4 * k for k in range(n)]
    v[m - 1] = 4 * (m - 1) + 1
    v[m] = 4 * m + 1
    with assert_fast(2.0):
        got = twoSum(v, 8 * m - 2)
    assert got == [m, m + 1]
