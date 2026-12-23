import pytest

from sort_an_array import mergeSort, quickSort, heapSort
from dsa_helpers import rand_int, rand_list, assert_fast

INT_MIN, INT_MAX = -(2**31), 2**31 - 1

# Large size (C++ uses 200,000): 100,000 keeps every pure-Python reference well under 0.5 s, while a
# fixed-pivot Lomuto quicksort (~5*10^9 steps on sorted input) is far over 2 s.
LARGE = 100_000

SORTS = pytest.mark.parametrize("f", [mergeSort, quickSort, heapSort], ids=["mergeSort", "quickSort", "heapSort"])


# Sort a copy with the built-in sorted() and compare.
def check_sorts(f, a):
    expected = sorted(a)
    got = list(a)
    f(got)
    ok = got == expected  # a bool, so a failing large case does not print every element
    assert ok, f"{f.__name__} did not sort the list in place (n={len(a)}, first 10 got {got[:10]})"


@SORTS
def test_examples(f):
    a = [5, 2, 3, 1]
    f(a)
    assert a == [1, 2, 3, 5]
    b = [5, 1, 1, 2, 0, 0]
    f(b)
    assert b == [0, 0, 1, 1, 2, 5]


@SORTS
def test_empty(f):
    a = []
    f(a)
    assert a == []


@SORTS
def test_one_element(f):
    a = [42]
    f(a)
    assert a == [42]


@SORTS
def test_two_elements(f):
    check_sorts(f, [2, 1])
    check_sorts(f, [1, 2])


@SORTS
def test_already_sorted(f):
    check_sorts(f, [1, 2, 3, 4, 5, 6, 7, 8])


@SORTS
def test_reversed(f):
    check_sorts(f, [9, 8, 7, 6, 5, 4, 3, 2, 1])


@SORTS
def test_all_equal(f):
    check_sorts(f, [3] * 17)


@SORTS
def test_int_min_and_int_max(f):
    check_sorts(f, [INT_MAX, 0, INT_MIN, INT_MAX, -1, INT_MIN, 1])
    check_sorts(f, [INT_MAX, INT_MIN])


@SORTS
def test_500_random_lists_against_sorted(f):
    for _ in range(500):
        # Narrow value range so duplicates are common.
        check_sorts(f, rand_list(rand_int(0, 60), -20, 20))


def timed_sort(f, a):
    expected = sorted(a)
    with assert_fast(2.0):
        f(a)
    ok = a == expected
    assert ok, f"{f.__name__} did not sort the list in place (n={len(a)})"


def test_large_input_mergeSort():
    timed_sort(mergeSort, rand_list(LARGE, -1_000_000_000, 1_000_000_000))


def test_large_input_heapSort():
    timed_sort(heapSort, rand_list(LARGE, -1_000_000_000, 1_000_000_000))


# Sorted and all-equal input make a fixed pivot with plain Lomuto quadratic. (The random case also
# guarantees the stub, which leaves its input alone, fails here.)
def test_large_input_quickSort_random():
    timed_sort(quickSort, rand_list(LARGE, -1_000_000_000, 1_000_000_000))


def test_large_input_quickSort_sorted():
    timed_sort(quickSort, list(range(LARGE)))


def test_large_input_quickSort_all_equal():
    timed_sort(quickSort, [7] * LARGE)
