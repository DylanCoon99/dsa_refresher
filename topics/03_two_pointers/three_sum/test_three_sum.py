import itertools
import random

import pytest

from three_sum import threeSum
from dsa_helpers import rand_int, rand_list, assert_fast


# Sort each triplet, then the list, so that any valid output order compares equal.
def normalize(triples):
    return sorted(sorted(t) for t in triples)


def brute(nums):
    found = {tuple(sorted(c)) for c in itertools.combinations(nums, 3) if sum(c) == 0}
    return [list(t) for t in sorted(found)]


def test_examples():
    assert normalize(threeSum([-1, 0, 1, 2, -1, -4])) == [[-1, -1, 2], [-1, 0, 1]]
    assert normalize(threeSum([0, 1, 1])) == []
    assert normalize(threeSum([0, 0, 0, 0])) == [[0, 0, 0]]


@pytest.mark.parametrize(
    "nums, want",
    [
        ([], []),
        ([0, 0], []),
        ([1, -3, 2], [[-3, 1, 2]]),
        ([0, 0, 0], [[0, 0, 0]]),
        ([0] * 50, [[0, 0, 0]]),
        ([0, 0, 5, 6], []),
        ([1, 2, 3, 4, 5], []),
        ([-1, -2, -3, -4], []),
        ([1, 2, -10, 5, 7], []),
        (
            [-2, -2, -2, 0, 0, 0, 2, 2, 2, 1, 1, -1, -1],
            [[-2, 0, 2], [-2, 1, 1], [-1, -1, 2], [-1, 0, 1], [0, 0, 0]],
        ),
        ([-4, -4, 2, 2, 2, 2, -4, 0], [[-4, 2, 2]]),
        ([-100000, 100000, 0, 100000, -100000], [[-100000, 0, 100000]]),
        ([3, -2, 1, 0, -1, 2, -3], brute([3, -2, 1, 0, -1, 2, -3])),
    ],
    ids=[
        "empty",
        "fewer than three elements",
        "exactly three, valid",
        "all zeros",
        "many zeros",
        "two zeros are not enough",
        "no answer, all positive",
        "no answer, all negative",
        "no answer, mixed",
        "many duplicates",
        "one value repeated with its negation",
        "extreme values",
        "unsorted input",
    ],
)
def test_edge_cases(nums, want):
    assert normalize(threeSum(list(nums))) == want


def test_randomized():
    for _ in range(300):
        nums = rand_list(rand_int(0, 14), -6, 6)
        assert normalize(threeSum(list(nums))) == brute(nums), f"nums={nums}"


def test_large_input():
    # 3000 pseudo-random values; O(n^3) would need ~4.5*10^9 triple checks.
    # Local generator (not the shared rng()) so the input does not depend on which tests ran first.
    gen = random.Random(12345)
    nums = [gen.randint(-100_000, 100_000) for _ in range(3000)]
    with assert_fast(2.0):
        got = threeSum(list(nums))
    assert len(got) == 16006
    # Spot-check the contract on every triplet.
    seen = set()
    for tr in got:
        assert len(tr) == 3, f"triplet {tr!r} does not have 3 values"
        assert sum(tr) == 0, f"triplet {tr!r} does not sum to 0"
        key = tuple(sorted(tr))
        assert key not in seen, f"triplet {key} reported twice"
        seen.add(key)
