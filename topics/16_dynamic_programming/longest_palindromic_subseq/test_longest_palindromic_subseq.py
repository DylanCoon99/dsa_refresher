import pytest

from dsa_helpers import assert_fast, rand_int, rand_string
from longest_palindromic_subseq import longestPalindromeSubseq


# Try every subsequence (2^n masks) and keep the longest palindrome.
def brute(s):
    n = len(s)
    best = 0
    for mask in range(1, 1 << n):
        t = "".join(s[i] for i in range(n) if mask >> i & 1)
        if t == t[::-1]:
            best = max(best, len(t))
    return best


def alternating(pair, n):
    return "".join(pair[i % 2] for i in range(n))


def test_examples():
    assert longestPalindromeSubseq("bbbab") == 4
    assert longestPalindromeSubseq("cbbd") == 2
    assert longestPalindromeSubseq("a") == 1


@pytest.mark.parametrize(
    "s, expected",
    [
        ("z", 1),
        ("aaaa", 4),
        ("aa", 2),
        ("abcdef", 1),
        ("ab", 1),
        ("racecar", 7),
        ("abba", 4),
        ("agbdba", 5),  # "abdba"
        ("character", 5),  # "carac"
    ],
    ids=[
        "single char",
        "all the same, four",
        "all the same, two",
        "no repeated characters",
        "two different characters",
        "palindrome, odd length",
        "palindrome, even length",
        "not contiguous 1",
        "not contiguous 2",
    ],
)
def test_edge_cases(s, expected):
    assert longestPalindromeSubseq(s) == expected


def test_randomized_vs_brute_force():
    for _ in range(300):
        s = rand_string(rand_int(1, 12), "a", chr(ord("a") + rand_int(1, 4)))
        assert longestPalindromeSubseq(s) == brute(s), f"s = {s!r}"


def test_large_input():
    # (ab)^500: dropping the last character leaves "abab...a" of length 999, which is a palindrome; the whole
    # string is not a palindrome, so the answer is 999.
    s = alternating("ab", 1000)
    with assert_fast(2.0):
        got = longestPalindromeSubseq(s)
    assert got == 999
    # a^500 b^500: every a comes before every b, so a subsequence using both letters starts with an a and ends
    # with a b and is not a palindrome. The best is one letter alone: 500.
    s = "a" * 500 + "b" * 500
    with assert_fast(2.0):
        got = longestPalindromeSubseq(s)
    assert got == 500
