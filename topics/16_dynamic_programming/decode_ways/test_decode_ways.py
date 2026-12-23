import pytest

from decode_ways import numDecodings
from dsa_helpers import assert_fast, rand_int


# Enumerate every way to cut s (a bitmask over the n-1 gaps), then check each piece is 1..26 with no
# leading zero. Pieces longer than 2 digits can never be valid, so they are rejected.
def brute(s):
    n = len(s)
    count = 0
    for mask in range(1 << (n - 1)):
        ok = True
        start = 0
        for i in range(1, n + 1):
            if i < n and not (mask >> (i - 1) & 1):  # no cut before position i
                continue
            piece = s[start:i]
            start = i
            if len(piece) > 2 or piece[0] == "0" or int(piece) > 26:
                ok = False
                break
        if ok:
            count += 1
    return count


# The number of decodings of n ones is the (n+1)-th Fibonacci number (F1 = F2 = 1).
def fib(k):
    a, b = 0, 1
    for _ in range(k):
        a, b = b, a + b
    return a


def test_examples():
    assert numDecodings("12") == 2
    assert numDecodings("226") == 3
    assert numDecodings("06") == 0


@pytest.mark.parametrize(
    "s, expected",
    [
        ("0", 0),
        ("06", 0),
        ("10", 1),
        ("100", 0),
        ("230", 0),
        ("301", 0),
        ("2101", 1),
        ("1001", 0),
    ],
    ids=["0", "06", "10", "100", "230", "301", "2101", "1001"],
)
def test_zeros(s, expected):
    assert numDecodings(s) == expected


@pytest.mark.parametrize(
    "s, expected",
    [("27", 1), ("2727", 1), ("26", 2)],
    ids=["27", "2727", "26"],
)
def test_two_digit_numbers_above_26_are_not_letters(s, expected):
    assert numDecodings(s) == expected


def test_single_characters():
    assert numDecodings("1") == 1
    assert numDecodings("9") == 1


def test_mixed():
    assert numDecodings("11106") == 2
    assert numDecodings("123456") == 3


def test_a_run_of_ones_follows_the_fibonacci_numbers():
    for n in range(1, 31):
        assert numDecodings("1" * n) == fib(n + 1), f"n = {n}"


def test_randomized_vs_brute_force():
    for _ in range(400):
        # Mostly 0, 1 and 2 (the digits that make two-digit pieces interesting), sometimes larger.
        s = "".join(str(rand_int(3, 9) if rand_int(0, 4) == 0 else rand_int(0, 2)) for _ in range(rand_int(1, 12)))
        assert numDecodings(s) == brute(s), f"s = {s!r}"


def test_large_input():
    # 45 ones: fib(46) = 1836311903 decodings, but ~1.8e9 calls without a cache.
    with assert_fast(2.0):
        got = numDecodings("1" * 45)
    assert got == 1836311903
    # 45 ones then "00": the final 0 can never be decoded, so the answer is 0, but a cache-free recursion
    # only discovers that at the end of each of its ~fib(46) paths.
    with assert_fast(2.0):
        got = numDecodings("1" * 45 + "00")
    assert got == 0
