from sieve import primesUpTo
from dsa_helpers import assert_fast


def is_prime(x):
    if x < 2:
        return False
    d = 2
    while d * d <= x:
        if x % d == 0:
            return False
        d += 1
    return True


def test_examples():
    assert primesUpTo(10) == [2, 3, 5, 7]
    assert primesUpTo(2) == [2]
    assert primesUpTo(1) == []


def test_n_0_and_n_1():
    assert primesUpTo(0) == []
    assert primesUpTo(1) == []


def test_n_2_and_n_3():
    assert primesUpTo(2) == [2]
    assert primesUpTo(3) == [2, 3]


def test_n_is_a_composite_just_above_a_prime():
    assert primesUpTo(4) == [2, 3]


def test_n_100_has_25_primes_the_last_being_97():
    got = primesUpTo(100)
    assert len(got) == 25, f"expected 25 primes, got {len(got)}"
    assert got[0] == 2
    assert got[-1] == 97


def test_bound_is_inclusive_when_n_is_prime():
    got = primesUpTo(97)
    assert got, "expected a non-empty list"
    assert got[-1] == 97
    assert len(got) == 25


def test_against_trial_division_for_n_up_to_10000():
    # Checks n = 0..59, every 97th n, and n = 9991..10000. `expected` is the running list of primes <= n.
    expected = []
    for n in range(10_001):
        if is_prime(n):
            expected.append(n)
        if n % 97 == 0 or n < 60 or n > 9_990:
            assert primesUpTo(n) == expected, f"n={n}"


def test_large_input():
    # pi(5*10^6) = 348513 and the largest prime below 5*10^6 is 4999999.
    # Trial division needs about 25 s here.
    with assert_fast(2.0):
        got = primesUpTo(5_000_000)
    assert len(got) == 348_513, f"expected 348513 primes, got {len(got)}"
    assert got[0] == 2
    assert got[-1] == 4_999_999
