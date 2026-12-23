from collections import Counter

import pytest

from top_k_frequent import topKFrequent
from dsa_helpers import rng, rand_int, rand_list, assert_fast

INT_MIN = -(2**31)
INT_MAX = 2**31 - 1


def test_examples():
    assert sorted(topKFrequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert sorted(topKFrequent([5], 1)) == [5]
    assert sorted(topKFrequent([4, 4, 4, 6, 6, 9], 3)) == [4, 6, 9]


@pytest.mark.parametrize(
    "nums, k, want",
    [
        ([3, 1, 2, 3, 1, 3], 3, [1, 2, 3]),
        ([-1, -1, -2, -2, -2, 7], 2, [-2, -1]),
        ([-5, -5, -5, 0, 0, 9], 1, [-5]),
        ([INT_MIN, INT_MIN, INT_MAX, 0], 1, [INT_MIN]),
        ([2, 2, 2, 2], 1, [2]),
        ([1, 2, 3, 3, 3, 2, 3, 0], 1, [3]),
    ],
    ids=[
        "k equals the number of distinct values",
        "negative values, k=2",
        "negative values, k=1",
        "extreme values",
        "a single value repeated",
        "the most frequent value is not the first or the largest",
    ],
)
def test_edge_cases(nums, k, want):
    assert sorted(topKFrequent(nums, k)) == want


def test_randomized():
    checked = 0
    for _ in range(500):
        nums = rand_list(rand_int(1, 30), -6, 6)
        by_freq = Counter(nums).most_common()  # (value, count), count descending
        k = rand_int(1, len(by_freq))
        # Only keep inputs whose answer is unique.
        if k < len(by_freq) and by_freq[k - 1][1] == by_freq[k][1]:
            continue
        want = sorted(v for v, _ in by_freq[:k])
        assert sorted(topKFrequent(nums, k)) == want, f"nums={nums}, k={k}"
        checked += 1
    assert checked > 50


def test_large_input():
    # Value v (1..300) appears v times (counts all distinct, 45 150 elements), plus 54 850
    # distinct singleton values: 10^5 elements and ~55 000 distinct values. Counting every
    # distinct value with a separate pass over nums does ~5*10^9 comparisons.
    nums = [v for v in range(1, 301) for _ in range(v)]
    nums += range(1_000, 1_000 + 54_850)
    assert len(nums) == 100_000
    rng().shuffle(nums)
    with assert_fast(2.0):
        got = topKFrequent(nums, 3)
    assert sorted(got) == [298, 299, 300]
