import bisect

from median_finder import MedianFinder
from dsa_helpers import rand_int, assert_fast

INT_MIN = -(2**31)
INT_MAX = 2**31 - 1


def check_median(m, expected):
    got = m.findMedian()
    assert isinstance(got, float), f"findMedian must return a float, got {got!r}"
    assert got == expected, f"expected {expected}, got {got}"


def test_examples():
    a = MedianFinder()
    a.addNum(1)
    a.addNum(2)
    check_median(a, 1.5)
    a.addNum(3)
    check_median(a, 2.0)

    b = MedianFinder()
    b.addNum(5)
    check_median(b, 5.0)
    b.addNum(-1)
    check_median(b, 2.0)


def test_odd_and_even_counts():
    m = MedianFinder()
    for v, expected in [(10, 10.0), (20, 15.0), (30, 20.0), (40, 25.0), (50, 30.0)]:
        m.addNum(v)
        check_median(m, expected)


def test_descending_input():
    m = MedianFinder()
    for v in [9, 7, 5, 3, 1]:
        m.addNum(v)
    check_median(m, 5.0)
    m.addNum(0)
    check_median(m, 4.0)


def test_negatives():
    m = MedianFinder()
    m.addNum(-4)
    check_median(m, -4.0)
    m.addNum(-3)
    check_median(m, -3.5)
    m.addNum(-10)
    check_median(m, -4.0)


def test_duplicates():
    m = MedianFinder()
    for _ in range(5):
        m.addNum(7)
    check_median(m, 7.0)
    m.addNum(8)
    check_median(m, 7.0)


def test_int_max_twice():
    m = MedianFinder()
    m.addNum(INT_MAX)
    m.addNum(INT_MAX)
    check_median(m, 2147483647.0)


def test_int_min_and_int_max_values():
    m = MedianFinder()
    m.addNum(INT_MIN)
    m.addNum(INT_MIN)
    check_median(m, -2147483648.0)
    n = MedianFinder()
    n.addNum(INT_MIN)
    n.addNum(INT_MAX)
    check_median(n, -0.5)


def test_repeated_queries_do_not_change_the_answer():
    m = MedianFinder()
    m.addNum(1)
    m.addNum(4)
    check_median(m, 2.5)
    check_median(m, 2.5)


def test_randomized_vs_brute_force():
    # Model: a sorted list with ordered insertion.
    model = []
    m = MedianFinder()
    for _ in range(10_000):
        if not model or rand_int(0, 2) != 0:
            v = rand_int(-1000, 1000)
            m.addNum(v)
            bisect.insort(model, v)
        if model and rand_int(0, 1) == 0:
            n = len(model)
            expected = float(model[n // 2]) if n % 2 == 1 else (model[n // 2 - 1] + model[n // 2]) / 2.0
            check_median(m, expected)


def test_large_input():
    # 10^5 adds, each followed by a query. Values are added from the outside in: 1, N, 2, N-1, ...
    # so the median is known analytically. After 2m adds the collection is {1..m} + {N-m+1..N}
    # and the median is (N+1)/2; after 2m+1 adds the median is m+1. Sorting on each query is
    # O(n log n) per call; inserting into a sorted list is not designed to be rejected.
    N = 100_000
    lo, hi = 1, N
    values = []
    expected = []
    for i in range(1, N + 1):
        if i % 2 == 1:
            values.append(lo)
            lo += 1
        else:
            values.append(hi)
            hi -= 1
        expected.append((N + 1) / 2.0 if i % 2 == 0 else float((i + 1) // 2))
    got = []
    with assert_fast(2.0):
        mf = MedianFinder()
        for v in values:
            mf.addNum(v)
            got.append(mf.findMedian())
    wrong = sum(1 for a, b in zip(got, expected) if a != b)
    assert wrong == 0
