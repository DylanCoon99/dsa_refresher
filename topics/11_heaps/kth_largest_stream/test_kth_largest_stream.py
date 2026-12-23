import heapq

from kth_largest_stream import KthLargest
from dsa_helpers import rand_int, rand_list, assert_fast

INT_MIN = -(2**31)
INT_MAX = 2**31 - 1


def test_examples():
    a = KthLargest(3, [4, 5, 8, 2])
    assert a.add(3) == 4
    assert a.add(5) == 5
    assert a.add(10) == 5
    assert a.add(9) == 8
    assert a.add(4) == 8

    b = KthLargest(1, [])
    assert b.add(-3) == -3
    assert b.add(-1) == -1

    c = KthLargest(3, [1, 2])
    assert c.add(3) == 1


def test_nums_shorter_than_k():
    kl = KthLargest(4, [10, 20, 30])
    assert kl.add(5) == 5
    assert kl.add(25) == 10
    assert kl.add(1) == 10


def test_empty_nums_with_k_1_tracks_the_maximum():
    kl = KthLargest(1, [])
    assert kl.add(2) == 2
    assert kl.add(-7) == 2
    assert kl.add(9) == 9


def test_negatives():
    kl = KthLargest(2, [-5, -1, -9])
    assert kl.add(-3) == -3
    assert kl.add(-2) == -2
    assert kl.add(-10) == -2


def test_duplicates_count_separately():
    kl = KthLargest(3, [5, 5])
    assert kl.add(5) == 5
    assert kl.add(7) == 5
    assert kl.add(7) == 5
    assert kl.add(7) == 7


def test_extreme_values():
    kl = KthLargest(2, [INT_MIN])
    assert kl.add(INT_MAX) == INT_MIN
    assert kl.add(INT_MAX) == INT_MAX


def test_randomized_vs_brute_force():
    for _ in range(300):
        k = rand_int(1, 6)
        nums = rand_list(rand_int(k - 1, 10), -20, 20)
        kl = KthLargest(k, list(nums))
        model = list(nums)
        for _ in range(20):
            v = rand_int(-20, 20)
            model.append(v)
            expected = sorted(model, reverse=True)[k - 1]
            assert kl.add(v) == expected


def test_large_input():
    # k = 10^4, 10^4 initial values, 10^5 adds. Expected answers come from a separate min-heap
    # model inside the test. Re-sorting on each add costs about 10^5 * 10^5 * log work.
    k, adds = 10_000, 100_000
    nums = rand_list(k, -1_000_000, 1_000_000)
    vals = rand_list(adds, -1_000_000, 1_000_000)
    model = list(nums)
    heapq.heapify(model)
    expected = []
    for v in vals:
        if v > model[0]:
            heapq.heapreplace(model, v)
        expected.append(model[0])

    got = []
    with assert_fast(2.0):
        kl = KthLargest(k, nums)
        for v in vals:
            got.append(kl.add(v))
    mismatches = sum(1 for a, b in zip(got, expected) if a != b)
    assert mismatches == 0
