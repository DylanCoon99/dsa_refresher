import heapq
import random

import pytest

from sliding_window_max import maxSlidingWindow
from dsa_helpers import rand_int, rand_list, assert_fast


# O(n * k): scan every window.
def brute(a, k):
    return [max(a[i : i + k]) for i in range(len(a) - k + 1)]


def test_examples():
    assert maxSlidingWindow([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert maxSlidingWindow([1], 1) == [1]
    assert maxSlidingWindow([9, 8, 7, 6], 2) == [9, 8, 7]


@pytest.mark.parametrize(
    "nums, k, want",
    [
        ([4, -2, 7, 7, 0], 1, [4, -2, 7, 7, 0]),
        ([3, 9, -4, 6], 4, [9]),
        ([9, 7, 5, 3, 1], 3, [9, 7, 5]),
        ([1, 3, 5, 7, 9], 3, [5, 7, 9]),
        ([-5, -3, -8, -1, -9], 2, [-3, -3, -1, -1]),
        ([2, 2, 2, 2], 3, [2, 2]),
        ([10, 1, 2, 3, 4], 2, [10, 2, 3, 4]),
        ([-10_000, 10_000, -10_000], 2, [10_000, 10_000]),
    ],
    ids=[
        "k = 1 returns the array itself",
        "k = n gives one maximum",
        "decreasing input",
        "increasing input",
        "all negatives",
        "all equal",
        "maximum leaves the window",
        "extreme values",
    ],
)
def test_edge_cases(nums, k, want):
    assert maxSlidingWindow(nums, k) == want


def test_randomized():
    for _ in range(300):
        a = rand_list(rand_int(1, 30), -10, 10)
        k = rand_int(1, len(a))
        assert maxSlidingWindow(a, k) == brute(a, k), f"nums={a} k={k}"


def test_large_input():
    # n = 10^5 random values, k = 50000: 50001 windows of 50000 elements each, so scanning every
    # window is 2.5*10^9 steps. Expected output is built with a max-heap and lazy deletion (O(n log n)).
    n, k = 100_000, 50_000
    gen = random.Random(2468)
    a = [gen.randint(-10_000, 10_000) for _ in range(n)]
    heap = [(-a[i], i) for i in range(k)]
    heapq.heapify(heap)
    expected = []
    for i in range(k - 1, n):
        if i >= k:
            heapq.heappush(heap, (-a[i], i))
        while heap[0][1] <= i - k:
            heapq.heappop(heap)
        expected.append(-heap[0][0])
    with assert_fast(2.0):
        got = maxSlidingWindow(a, k)
    assert len(got) == len(expected)
    assert got == expected
