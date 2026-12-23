import pytest

from sum_two_integers import getSum
from dsa_helpers import rand_int, assert_fast

INT_MIN = -(2**31)
INT_MAX = 2**31 - 1


def test_examples():
    assert getSum(1, 2) == 3
    assert getSum(-1, 1) == 0
    assert getSum(INT_MAX, INT_MIN) == -1


def test_negative_inputs_terminate():
    # Python ints are unbounded, so an XOR/AND-carry loop on negative values never ends unless the
    # intermediate values are masked to 32 bits. If this test hangs, that is the bug.
    with assert_fast(1.0):
        assert getSum(-1, 1) == 0
        assert getSum(-5, -7) == -12


def test_zeros():
    assert getSum(0, 0) == 0
    assert getSum(0, 5) == 5
    assert getSum(-7, 0) == -7


def test_both_negative():
    assert getSum(-2, -3) == -5
    assert getSum(-100, -23) == -123


def test_mixed_signs():
    assert getSum(5, -3) == 2
    assert getSum(-5, 3) == -2
    assert getSum(3, -5) == -2
    assert getSum(20, -20) == 0


def test_minus_1_and_1():
    assert getSum(-1, 1) == 0
    assert getSum(1, -1) == 0


def test_int_max_plus_int_min_is_minus_1():
    assert getSum(INT_MAX, INT_MIN) == -1
    assert getSum(INT_MIN, INT_MAX) == -1


def test_sums_at_the_edges_of_int():
    assert getSum(INT_MAX, 0) == INT_MAX
    assert getSum(INT_MAX - 1, 1) == INT_MAX
    assert getSum(INT_MIN, 0) == INT_MIN
    assert getSum(INT_MIN + 1, -1) == INT_MIN
    assert getSum(INT_MIN, 1) == INT_MIN + 1


def test_long_carry_chains():
    assert getSum(0x7FFFFFFF, 0) == 0x7FFFFFFF
    assert getSum(0x3FFFFFFF, 1) == 0x40000000
    assert getSum(-1, -1) == -2


def test_randomized_vs_the_plus_operator():
    for trial in range(500):
        a = rand_int(-1_000_000_000, 1_000_000_000)
        b = rand_int(-1_000_000_000, 1_000_000_000)
        if trial % 4 == 0:
            a = rand_int(-100, 100)
            b = rand_int(-100, 100)
        assert getSum(a, b) == a + b, f"a={a} b={b}"  # |a + b| <= 2e9 < 2^31
