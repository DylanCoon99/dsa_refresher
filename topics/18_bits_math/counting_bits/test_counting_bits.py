import pytest

from counting_bits import countBits
from dsa_helpers import assert_fast


def first_mismatch(got):
    for i, g in enumerate(got):
        if g != i.bit_count():
            return i
    return None


def test_examples():
    assert countBits(2) == [0, 1, 1]
    assert countBits(5) == [0, 1, 1, 2, 1, 2]
    assert countBits(0) == [0]


def test_n_0():
    assert countBits(0) == [0]


def test_n_1():
    assert countBits(1) == [0, 1]


def test_n_is_a_power_of_two():
    got = countBits(16)
    assert len(got) == 17, f"expected length 17, got {len(got)}"
    assert got[15] == 4
    assert got[16] == 1


def test_n_8():
    assert countBits(8) == [0, 1, 1, 2, 1, 2, 2, 3, 1]


@pytest.mark.parametrize("n", [3, 7, 8, 9, 100, 1023, 1024, 5000])
def test_against_bit_count_for_every_i_up_to_n(n):
    got = countBits(n)
    assert len(got) == n + 1, f"expected length {n + 1}, got {len(got)}"
    i = first_mismatch(got)
    assert i is None, f"n={n}: ans[{i}] = {got[i]}, expected {i.bit_count()}"


def test_large_input():
    # This checks length and values at n = 3*10^6. A per-number bit count is also fast enough
    # (the O(n) recurrence is the learning target, not something the timeout enforces).
    n = 3_000_000
    with assert_fast(2.0):
        got = countBits(n)
    assert len(got) == n + 1, f"expected length {n + 1}, got {len(got)}"
    i = first_mismatch(got)
    assert i is None, f"ans[{i}] = {got[i]}, expected {i.bit_count()}"
