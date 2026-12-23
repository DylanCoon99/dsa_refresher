import math

from pow_x_n import myPow
from dsa_helpers import rand_int, assert_fast

INT_MIN = -(2**31)
INT_MAX = 2**31 - 1


# Relative closeness (absolute near 0).
def close(got, want, rel):
    return abs(got - want) <= rel * max(1.0, abs(want))


def test_examples():
    assert close(myPow(2.0, 10), 1024.0, 1e-12)
    assert close(myPow(2.0, -2), 0.25, 1e-12)
    assert myPow(5.0, 0) == 1.0


def test_n_0():
    assert myPow(5.0, 0) == 1.0
    assert myPow(-3.5, 0) == 1.0
    assert myPow(0.0, 0) == 1.0


def test_n_1():
    assert myPow(-3.5, 1) == -3.5


def test_a_negative_n():
    assert close(myPow(2.0, -3), 0.125, 1e-12)
    assert close(myPow(4.0, -1), 0.25, 1e-12)
    assert close(myPow(-2.0, -3), -0.125, 1e-12)


def test_a_negative_base():
    assert myPow(-2.0, 3) == -8.0
    assert myPow(-2.0, 4) == 16.0


def test_n_is_int_min():
    # Python ints don't overflow, but this is still the classic value to check: -n = 2**31 is
    # not a 32-bit int, and the loop must still stop after about 32 steps.
    assert myPow(1.0, INT_MIN) == 1.0
    assert myPow(-1.0, INT_MIN) == 1.0  # INT_MIN is even
    assert myPow(2.0, INT_MIN) == 0.0  # 2^-2147483648 underflows to 0


def test_n_is_int_max_with_base_plus_or_minus_1():
    assert myPow(1.0, INT_MAX) == 1.0
    assert myPow(-1.0, INT_MAX) == -1.0  # INT_MAX is odd


def test_n_is_int_max_with_base_0_and_int_min_plus_1_with_base_minus_1():
    assert myPow(0.0, INT_MAX) == 0.0
    assert myPow(-1.0, INT_MIN + 1) == -1.0


def test_base_half_with_large_negative_n_is_exactly_a_power_of_two():
    assert myPow(0.5, -1000) == math.ldexp(1.0, 1000)


def test_randomized_vs_builtin_pow_within_1e_9_relative_error():
    for _ in range(400):
        x = rand_int(5, 15) / 10.0 + rand_int(0, 999) / 1e6  # roughly 0.5 .. 1.5
        n = rand_int(-1000, 1000)
        want = x**n
        # Skip cases where the exact result is outside the comfortable double range.
        if not math.isfinite(want) or want == 0.0:
            continue
        assert close(myPow(x, n), want, 1e-9), f"x={x} n={n}"


def test_large_input():
    # 20000 calls at n = INT_MAX. Bases +-1 have exact answers (INT_MAX is odd); a loop that
    # multiplies n times would need about 2*10^9 steps per call.
    calls = 20_000
    bad = None
    with assert_fast(2.0):
        for i in range(calls):
            x = 1.0 if i % 2 == 0 else -1.0
            if myPow(x, INT_MAX) != x:
                bad = x
                break
    assert bad is None, f"myPow({bad}, INT_MAX) was not exactly {bad}"
    # x = 1 + 2^-30 is exactly representable and (1 + 2^-30)^INT_MAX is about e^2. Rounding error
    # grows with n, so the tolerance here is looser than for small n.
    x = 1.0 + math.ldexp(1.0, -30)
    with assert_fast(2.0):
        got = myPow(x, INT_MAX)
    assert close(got, x**INT_MAX, 1e-5)
