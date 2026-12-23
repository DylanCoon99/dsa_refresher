from bisect import bisect_left, bisect_right

from bounds import lowerBound, upperBound
from dsa_helpers import rand_int, rand_list

INT_MIN = -(2**31)
INT_MAX = 2**31 - 1


# bisect is used here only as the reference to compare against.
def check_both(a, x):
    assert lowerBound(a, x) == bisect_left(a, x), f"lowerBound({a}, {x})"
    assert upperBound(a, x) == bisect_right(a, x), f"upperBound({a}, {x})"


def test_examples():
    assert lowerBound([1, 2, 2, 2, 5], 2) == 1
    assert upperBound([1, 2, 2, 2, 5], 2) == 4
    assert lowerBound([1, 2, 2, 2, 5], 3) == 4
    assert upperBound([1, 2, 2, 2, 5], 3) == 4
    assert lowerBound([], 7) == 0
    assert upperBound([], 7) == 0


def test_empty_array():
    check_both([], 0)


def test_x_below_the_minimum():
    check_both([3, 5, 7], 2)
    assert lowerBound([3, 5, 7], 2) == 0
    assert upperBound([3, 5, 7], 2) == 0


def test_x_above_the_maximum():
    check_both([3, 5, 7], 8)
    assert lowerBound([3, 5, 7], 8) == 3
    assert upperBound([3, 5, 7], 8) == 3


def test_all_equal():
    a = [4] * 9
    check_both(a, 4)
    check_both(a, 3)
    check_both(a, 5)
    assert lowerBound(a, 4) == 0
    assert upperBound(a, 4) == 9


def test_single_element():
    check_both([6], 5)
    check_both([6], 6)
    check_both([6], 7)


def test_int_min_and_int_max_queries():
    a = [-5, 0, 0, 12, 99]
    check_both(a, INT_MIN)
    check_both(a, INT_MAX)
    assert lowerBound(a, INT_MIN) == 0
    assert upperBound(a, INT_MAX) == 5


def test_int_min_and_int_max_stored_in_the_array():
    a = [INT_MIN, INT_MIN, 0, INT_MAX, INT_MAX]
    for x in (INT_MIN, INT_MIN + 1, -1, 0, 1, INT_MAX - 1, INT_MAX):
        check_both(a, x)
    assert lowerBound(a, INT_MIN) == 0
    assert upperBound(a, INT_MIN) == 2
    assert lowerBound(a, INT_MAX) == 3
    assert upperBound(a, INT_MAX) == 5


def test_randomized_vs_bisect():
    for _ in range(2000):
        a = sorted(rand_list(rand_int(0, 30), -15, 15))
        check_both(a, rand_int(-18, 18))
