import pytest

from find_min_rotated import findMin
from dsa_helpers import rand_int


# Move the last r elements to the front.
def rotate_right(v, r):
    return v[len(v) - r:] + v[:len(v) - r]


def ascending(n, start=0, step=1):
    return [start + i * step for i in range(n)]


def test_examples():
    assert findMin([3, 4, 5, 1, 2]) == 1
    assert findMin([4, 5, 6, 7, 0, 1, 2]) == 0
    assert findMin([11, 13, 15, 17]) == 11


def test_not_rotated():
    assert findMin([1, 2, 3, 4, 5]) == 1
    assert findMin([-9, -4, 0, 2, 8, 100]) == -9


def test_rotated_by_n_minus_1():
    assert findMin([2, 3, 4, 5, 1]) == 1
    assert findMin([10, 20, 30, 40, 50, 5]) == 5


def test_n1():
    assert findMin([42]) == 42
    assert findMin([-3]) == -3


def test_n2_both_orders():
    assert findMin([1, 2]) == 1
    assert findMin([2, 1]) == 1


def test_n3_every_rotation():
    assert findMin([1, 2, 3]) == 1
    assert findMin([3, 1, 2]) == 1
    assert findMin([2, 3, 1]) == 1


@pytest.mark.parametrize("n", range(1, 41))
def test_every_rotation_of_several_lengths(n):
    for r in range(n):
        nums = rotate_right(ascending(n, -20), r)
        assert findMin(nums) == -20, f"nums={nums}"


def test_randomized_vs_brute_force():
    for _ in range(300):
        n = rand_int(1, 60)
        base = ascending(n, rand_int(-100, 100), rand_int(1, 5))
        nums = rotate_right(base, rand_int(0, n - 1))
        assert findMin(nums) == min(nums), f"nums={nums}"
