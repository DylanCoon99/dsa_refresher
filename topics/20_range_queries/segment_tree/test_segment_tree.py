from segment_tree import SegmentTree
from dsa_helpers import rand_int, rand_list, assert_fast


def test_examples():
    t = SegmentTree([2, 4, 6, 8])
    assert t.query(0, 3) == 20
    assert t.query(1, 2) == 10
    t.update(1, 10)
    assert t.query(0, 3) == 26
    assert t.query(1, 1) == 10

    one = SegmentTree([5])
    assert one.query(0, 0) == 5


def test_n_equals_1():
    t = SegmentTree([7])
    assert t.query(0, 0) == 7
    t.update(0, -3)
    assert t.query(0, 0) == -3


def test_n_equals_7_every_range():
    v = [3, -1, 4, -1, 5, -9, 2]
    t = SegmentTree(list(v))
    for l in range(7):
        for r in range(l, 7):
            assert t.query(l, r) == sum(v[l : r + 1]), f"query({l}, {r})"


def test_n_equals_7_update_then_ranges():
    t = SegmentTree([1] * 7)
    t.update(6, 100)
    t.update(0, -50)
    assert t.query(0, 6) == 55
    assert t.query(0, 0) == -50
    assert t.query(5, 6) == 101


def test_update_assigns_rather_than_adds():
    t = SegmentTree([5, 5, 5])
    t.update(1, 5)
    assert t.query(0, 2) == 15
    t.update(1, 5)
    t.update(1, 2)
    assert t.query(1, 1) == 2
    assert t.query(0, 2) == 12


def test_extreme_values():
    t = SegmentTree([1_000_000_000, 1_000_000_000, 1_000_000_000])
    assert t.query(0, 2) == 3_000_000_000
    t.update(2, -1_000_000_000)
    assert t.query(0, 2) == 1_000_000_000


def test_randomized_vs_brute_force():
    for _ in range(20):
        n = rand_int(1, 40)
        arr = rand_list(n, -1000, 1000)
        t = SegmentTree(list(arr))
        for _ in range(500):
            if rand_int(0, 1) == 0:
                i = rand_int(0, n - 1)
                v = rand_int(-1000, 1000)
                t.update(i, v)
                arr[i] = v
            else:
                l = rand_int(0, n - 1)
                r = rand_int(l, n - 1)
                assert t.query(l, r) == sum(arr[l : r + 1]), f"query({l}, {r})"


def test_large_input():
    # n = 10^5 starting from all 1s; 10^5 calls = 25000 rounds of
    #   update(p, 3); query(p, n-1); query(0, n-1); query(0, p)   with p = 4j.
    # After round j, positions 0, 4, ..., 4j hold 3 and the rest hold 1, so the answers are closed-form.
    n = 100_000
    rounds = 25_000
    t = SegmentTree([1] * n)
    got = []
    with assert_fast(2.0):
        for j in range(rounds):
            p = 4 * j
            t.update(p, 3)
            got.append((t.query(p, n - 1), t.query(0, n - 1), t.query(0, p)))
    want = [((n - 4 * j) + 2, n + 2 * (j + 1), (4 * j + 1) + 2 * (j + 1)) for j in range(rounds)]
    assert got == want
