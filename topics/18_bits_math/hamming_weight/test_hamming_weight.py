import pytest

from hamming_weight import hammingWeight
from dsa_helpers import rng


# Obviously-correct reference: look at each of the 32 bits.
def brute(n):
    return sum((n >> bit) & 1 for bit in range(32))


def test_examples():
    assert hammingWeight(11) == 3
    assert hammingWeight(128) == 1
    assert hammingWeight(0xFFFFFFFF) == 32


def test_zero():
    assert hammingWeight(0) == 0


def test_all_bits_set():
    assert hammingWeight(0xFFFFFFFF) == 32


@pytest.mark.parametrize("k", range(32))
def test_power_of_two_has_one_set_bit(k):
    assert hammingWeight(1 << k) == 1


@pytest.mark.parametrize("k", range(1, 32))
def test_power_of_two_minus_one_has_k_set_bits(k):
    assert hammingWeight((1 << k) - 1) == k


def test_high_bit_only():
    assert hammingWeight(0x80000000) == 1


def test_alternating_bits():
    assert hammingWeight(0xAAAAAAAA) == 16
    assert hammingWeight(0x55555555) == 16


def test_randomized_vs_brute_force():
    for _ in range(500):
        n = rng().getrandbits(32)
        assert hammingWeight(n) == brute(n), f"n={n}"
