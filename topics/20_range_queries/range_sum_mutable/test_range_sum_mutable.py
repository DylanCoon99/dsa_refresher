from range_sum_mutable import NumArray
from dsa_helpers import rand_int, rand_list, assert_fast


def test_examples():
    a = NumArray([1, 3, 5])
    assert a.sumRange(0, 2) == 9
    a.update(1, 2)
    assert a.sumRange(0, 2) == 8

    one = NumArray([4])
    assert one.sumRange(0, 0) == 4


def test_update_to_the_same_value_changes_nothing():
    a = NumArray([2, 7, 1])
    a.update(1, 7)
    a.update(1, 7)
    assert a.sumRange(0, 2) == 10
    assert a.sumRange(1, 1) == 7


def test_update_the_first_and_last_positions():
    a = NumArray([1, 2, 3, 4, 5])
    a.update(0, 10)
    a.update(4, -10)
    assert a.sumRange(0, 4) == 9
    assert a.sumRange(0, 0) == 10
    assert a.sumRange(4, 4) == -10
    assert a.sumRange(1, 3) == 9


def test_n_equals_1_with_updates():
    a = NumArray([0])
    a.update(0, 5)
    assert a.sumRange(0, 0) == 5
    a.update(0, -5)
    assert a.sumRange(0, 0) == -5


def test_negatives():
    a = NumArray([-1, -2, -3])
    assert a.sumRange(0, 2) == -6
    a.update(1, 4)
    assert a.sumRange(0, 2) == 0


def test_randomized_vs_brute_force():
    for _ in range(20):
        n = rand_int(1, 40)
        arr = rand_list(n, -100, 100)
        a = NumArray(list(arr))
        for _ in range(500):
            if rand_int(0, 1) == 0:
                i = rand_int(0, n - 1)
                v = rand_int(-100, 100)
                a.update(i, v)
                arr[i] = v
            else:
                l = rand_int(0, n - 1)
                r = rand_int(l, n - 1)
                assert a.sumRange(l, r) == sum(arr[l : r + 1]), f"sumRange({l}, {r})"


def test_large_input():
    # n = 10^5, all 1s; 10^5 alternating calls: round j (0..49999) does update(2j, 5), then sumRange(j, n-1).
    # Positions 0, 2, ..., 2j hold 5 after the update; those at index >= j number j - ceil(j/2) + 1,
    # so the answer is (n - j) + 4 * (j - (j+1)/2 + 1). Closed form, nothing brute-forced in the timed region.
    n = 100_000
    rounds = 50_000
    a = NumArray([1] * n)
    got = []
    with assert_fast(2.0):
        for j in range(rounds):
            a.update(2 * j, 5)
            got.append(a.sumRange(j, n - 1))
    assert got == [(n - j) + 4 * (j - (j + 1) // 2 + 1) for j in range(rounds)]
