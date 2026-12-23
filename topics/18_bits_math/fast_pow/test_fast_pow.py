import pytest

from fast_pow import modPow
from dsa_helpers import rand_int, assert_fast

P = 1_000_000_007


# Obviously-correct reference for small exponents: multiply one factor at a time.
def naive(base, exp, mod):
    b = base % mod
    r = 1 % mod
    for _ in range(exp):
        r = r * b % mod
    return r


def test_examples():
    assert modPow(2, 10, 1000) == 24
    assert modPow(-2, 3, 5) == 2
    assert modPow(7, 0, 1) == 0


def test_exp_0_gives_1_when_mod_above_1():
    assert modPow(5, 0, 7) == 1
    assert modPow(0, 0, 7) == 1
    assert modPow(-4, 0, 2_000_000_000) == 1


def test_mod_1_gives_0():
    assert modPow(5, 3, 1) == 0
    assert modPow(0, 0, 1) == 0
    assert modPow(-9, 10**18, 1) == 0


def test_negative_base():
    assert modPow(-3, 1, 7) == 4
    assert modPow(-3, 2, 7) == 2
    assert modPow(-1, 10**18, 13) == 1
    assert modPow(-1, 999_999_999_999_999_999, 13) == 12


def test_base_at_least_mod():
    assert modPow(10, 2, 7) == 2
    assert modPow(10**12, 3, 1000) == 0
    assert modPow(P + 5, 4, P) == 625


def test_base_0_and_base_1():
    assert modPow(0, 5, 11) == 0
    assert modPow(1, 10**18, 11) == 1


def test_largest_allowed_mod():
    m = 2_000_000_000
    assert modPow(m - 1, 2, m) == 1
    assert modPow(m - 1, 3, m) == m - 1
    assert modPow(-1, 999_999_999_999_999_999, m) == m - 1


@pytest.mark.parametrize("a", [2, 3, 10, 123456789, P - 1, P + 2, -5])
def test_fermat_a_to_p_minus_1_is_1(a):
    assert modPow(a, P - 1, P) == 1


def test_fermat_multiple_of_p_never_reaches_1():
    assert modPow(P, P - 1, P) == 0


def test_randomized_vs_naive_loop():
    for _ in range(400):
        mod = rand_int(1, 2_000_000_000)
        if rand_int(0, 2) == 0:
            mod = rand_int(1, 50)
        base = rand_int(-2_000_000_000, 2_000_000_000)
        exp = rand_int(0, 1000)
        assert modPow(base, exp, mod) == naive(base, exp, mod), f"base={base} exp={exp} mod={mod}"


def test_randomized_vs_builtin_pow_with_huge_exponents():
    # The built-in three-argument pow is the oracle here; solutions must not call it.
    for _ in range(400):
        mod = rand_int(1, 2_000_000_000)
        base = rand_int(-(10**18), 10**18)
        exp = rand_int(0, 10**18)
        assert modPow(base, exp, mod) == pow(base, exp, mod), f"base={base} exp={exp} mod={mod}"


def test_large_input():
    # By Fermat, a^(k(p-1)) == 1 and a^(k(p-1)+1) == a (mod p) for a in 1..p-1, so the expected
    # values are known without computing any power. Both exponents are about 10^18.
    E = 10**18
    exp1 = E - E % (P - 1)  # a multiple of p-1
    exp2 = exp1 + 1
    assert exp2 <= E
    with assert_fast(2.0):
        got = [(modPow(a, exp1, P), modPow(a, exp2, P)) for a in range(2, 1002)]
    for a, (g1, g2) in zip(range(2, 1002), got):
        assert g1 == 1, f"a={a}: a^exp1 mod p should be 1, got {g1}"
        assert g2 == a, f"a={a}: a^exp2 mod p should be a, got {g2}"
