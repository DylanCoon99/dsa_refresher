import pytest

from reverse_bits import reverseBits
from dsa_helpers import rng


# Obviously-correct reference: write 32 binary digits, reverse the string, read it back.
def brute(n):
    return int(format(n, "032b")[::-1], 2)


def test_examples():
    assert reverseBits(1) == 0x80000000
    assert reverseBits(0x0000000F) == 0xF0000000
    assert reverseBits(0xFFFFFFFF) == 0xFFFFFFFF


def test_zero():
    assert reverseBits(0) == 0


def test_1_maps_to_the_top_bit_and_back():
    assert reverseBits(1) == 0x80000000
    assert reverseBits(0x80000000) == 1


def test_all_ones():
    assert reverseBits(0xFFFFFFFF) == 0xFFFFFFFF


@pytest.mark.parametrize("i", range(32))
def test_each_single_bit_moves_from_i_to_31_minus_i(i):
    assert reverseBits(1 << i) == 1 << (31 - i)


def test_leading_zeros_are_kept():
    assert reverseBits(0x00000002) == 0x40000000


def test_a_known_pattern():
    assert reverseBits(0x00000001 | 0x00000004) == 0xA0000000  # bits 0 and 2 -> bits 31 and 29
    assert reverseBits(0x0000FFFF) == 0xFFFF0000


@pytest.mark.parametrize("n", [0, 1, 0xDEADBEEF, 0x12345678, 0xFFFFFFFF])
def test_applying_it_twice_gives_the_original(n):
    assert reverseBits(reverseBits(n)) == n


def test_randomized_vs_brute_force():
    for _ in range(500):
        n = rng().getrandbits(32)
        assert reverseBits(n) == brute(n), f"n={n}"
