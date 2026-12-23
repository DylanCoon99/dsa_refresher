import pytest

from count_primes import countPrimes
from dsa_helpers import rand_int, assert_fast


def is_prime(x):
    if x < 2:
        return False
    d = 2
    while d * d <= x:
        if x % d == 0:
            return False
        d += 1
    return True


def brute(n):
    return sum(1 for i in range(2, n) if is_prime(i))


def test_examples():
    assert countPrimes(10) == 4
    assert countPrimes(2) == 0
    assert countPrimes(3) == 1


@pytest.mark.parametrize("n", [0, 1, 2], ids=["n=0", "n=1", "n=2"])
def test_n_below_three_gives_zero(n):
    assert countPrimes(n) == 0


def test_n_equals_three_gives_one():
    assert countPrimes(3) == 1


def test_bound_is_exclusive_when_n_is_prime():
    assert countPrimes(5) == 2  # 2, 3
    assert countPrimes(6) == 3  # 2, 3, 5
    assert countPrimes(97) == 24
    assert countPrimes(98) == 25


def test_n_100_has_25_primes_below_it():
    assert countPrimes(100) == 25


def test_randomized_vs_trial_division():
    for n in range(61):
        assert countPrimes(n) == brute(n), f"n={n}"
    for _ in range(150):
        n = rand_int(61, 3000)
        assert countPrimes(n) == brute(n), f"n={n}"


def test_large_input():
    # pi(3*10^6) = 216816, and 3*10^6 is not prime, so the count below n equals pi(n).
    # Trial division needs about 12 s here.
    with assert_fast(2.0):
        got = countPrimes(3_000_000)
    assert got == 216_816
