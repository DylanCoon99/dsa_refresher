from median_two_sorted import findMedianSortedArrays
from dsa_helpers import rand_int, rand_list

INT_MIN = -(2**31)
INT_MAX = 2**31 - 1


# Concatenate, sort, take the middle. Exact: the sum of two ints is exact and /2 is exact in a float.
def brute(a, b):
    allv = sorted(a + b)
    n = len(allv)
    if n % 2 == 1:
        return float(allv[n // 2])
    return (allv[n // 2 - 1] + allv[n // 2]) / 2


def check(a, b):
    got = findMedianSortedArrays(a, b)
    assert got == brute(a, b), f"nums1={a}, nums2={b}: got {got}"


def test_examples():
    assert findMedianSortedArrays([1, 3], [2]) == 2.0
    assert findMedianSortedArrays([1, 2], [3, 4]) == 2.5
    assert findMedianSortedArrays([], [5]) == 5.0


def test_one_array_empty():
    assert findMedianSortedArrays([], [1, 2, 3, 4]) == 2.5
    assert findMedianSortedArrays([7, 8, 9], []) == 8.0
    assert findMedianSortedArrays([], [-2]) == -2.0


def test_very_different_sizes():
    big = [i * 2 for i in range(100)]
    check([1], big)
    check([1000], big)
    check([-5], big)
    check([3, 4], big)
    check(big, [99, 101])


def test_all_of_nums1_smaller():
    assert findMedianSortedArrays([1, 2, 3], [10, 20, 30]) == 6.5
    assert findMedianSortedArrays([1, 2], [10, 20, 30]) == 10.0
    check([1, 2, 3, 4], [5, 6])


def test_all_of_nums1_larger():
    assert findMedianSortedArrays([10, 20, 30], [1, 2, 3]) == 6.5
    check([5, 6], [1, 2, 3, 4])


def test_odd_and_even_totals():
    assert findMedianSortedArrays([1, 4, 7], [2, 3]) == 3.0
    assert findMedianSortedArrays([1, 4, 7], [2, 3, 9]) == 3.5


def test_duplicates():
    assert findMedianSortedArrays([2, 2, 2], [2, 2]) == 2.0
    assert findMedianSortedArrays([1, 1], [1, 1]) == 1.0
    check([1, 2, 2, 3], [2, 2, 4])


def test_interleaved():
    check([1, 3, 5, 7], [2, 4, 6, 8])
    check([1, 3, 5, 7, 9], [2, 4, 6, 8])


def test_extreme_values():
    # Python ints do not overflow; these are plain value checks at the 32-bit extremes.
    assert findMedianSortedArrays([INT_MAX], [INT_MAX]) == float(INT_MAX)
    assert findMedianSortedArrays([INT_MIN], [INT_MIN]) == float(INT_MIN)
    assert findMedianSortedArrays([INT_MIN], [INT_MAX]) == -0.5
    assert findMedianSortedArrays([INT_MAX - 1, INT_MAX], []) == INT_MAX - 0.5


def test_negatives():
    check([-9, -5, -1], [-7, -3])
    check([-4, -2], [-3, 0, 5])


def test_randomized_vs_merge_and_take_the_middle():
    for _ in range(500):
        m, n = rand_int(0, 15), rand_int(0, 15)
        if m + n == 0:
            m = 1
        check(sorted(rand_list(m, -30, 30)), sorted(rand_list(n, -30, 30)))


def test_randomized_lopsided_sizes():
    for _ in range(100):
        a = sorted(rand_list(rand_int(0, 2), -100, 100))
        b = sorted(rand_list(rand_int(1, 60), -100, 100))
        check(a, b)
        check(b, a)
