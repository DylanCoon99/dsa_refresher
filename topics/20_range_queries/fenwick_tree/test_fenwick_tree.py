from fenwick_tree import FenwickTree
from dsa_helpers import rand_int, assert_fast


def test_examples():
    f = FenwickTree(5)
    f.add(0, 3)
    f.add(2, 4)
    f.add(4, -1)
    assert f.prefixSum(2) == 7
    assert f.prefixSum(4) == 6
    assert f.rangeSum(1, 3) == 4

    one = FenwickTree(1)
    one.add(0, 9)
    assert one.prefixSum(0) == 9
    assert one.prefixSum(-1) == 0

    zeros = FenwickTree(3)
    assert zeros.rangeSum(0, 2) == 0


def test_n_equals_1():
    f = FenwickTree(1)
    f.add(0, 5)
    f.add(0, 7)
    assert f.prefixSum(0) == 12
    assert f.rangeSum(0, 0) == 12
    assert f.prefixSum(-1) == 0


def test_range_sum_over_the_whole_array():
    n = 10
    f = FenwickTree(n)
    for i in range(n):
        f.add(i, i + 1)
    assert f.rangeSum(0, n - 1) == 55
    assert f.prefixSum(n - 1) == 55


def test_negative_deltas():
    f = FenwickTree(6)
    f.add(1, -4)
    f.add(3, 10)
    f.add(3, -15)
    f.add(5, -1)
    assert f.prefixSum(0) == 0
    assert f.prefixSum(1) == -4
    assert f.prefixSum(3) == -9
    assert f.rangeSum(2, 5) == -6
    assert f.rangeSum(0, 5) == -10


def test_large_deltas_accumulate():
    f = FenwickTree(4)
    for i in range(4):
        f.add(i, 1_000_000_000)
    f.add(0, 1_000_000_000)
    assert f.prefixSum(3) == 5_000_000_000


def test_randomized_vs_brute_force():
    for _ in range(20):
        n = rand_int(1, 60)
        f = FenwickTree(n)
        arr = [0] * n
        for _ in range(500):
            if rand_int(0, 1) == 0:
                i = rand_int(0, n - 1)
                d = rand_int(-1000, 1000)
                f.add(i, d)
                arr[i] += d
            else:
                l = rand_int(0, n - 1)
                r = rand_int(l, n - 1)
                assert f.rangeSum(l, r) == sum(arr[l : r + 1]), f"rangeSum({l}, {r})"
                assert f.prefixSum(r) == sum(arr[: r + 1]), f"prefixSum({r})"


def test_large_input():
    # n = 10^6 positions, 4*10^5 calls. Round k (k = 0..99999) does
    #   add(2k, k+1); add(2k+1, -1); prefixSum(2k+1); rangeSum(2k, 2k+1).
    # After round k the prefix over 0..2k+1 is (k+1)(k+2)/2 - (k+1) and the last pair sums to k.
    # Expected values are closed-form, so no brute force runs inside the timed region.
    n = 1_000_000
    rounds = 100_000
    f = FenwickTree(n)
    prefixes = []
    pairs = []
    with assert_fast(2.0):
        for k in range(rounds):
            f.add(2 * k, k + 1)
            f.add(2 * k + 1, -1)
            prefixes.append(f.prefixSum(2 * k + 1))
            pairs.append(f.rangeSum(2 * k, 2 * k + 1))
        total = f.rangeSum(0, n - 1)
    assert prefixes == [(k + 1) * (k + 2) // 2 - (k + 1) for k in range(rounds)]
    assert pairs == list(range(rounds))
    assert total == rounds * (rounds + 1) // 2 - rounds
