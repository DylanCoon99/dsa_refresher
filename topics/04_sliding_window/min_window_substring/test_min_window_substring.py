import random
from collections import Counter

import pytest

from min_window_substring import minWindow
from dsa_helpers import rand_int, rand_string, assert_fast


def covers(w, t):
    have = Counter(w)
    return all(have[c] >= need for c, need in Counter(t).items())


# Length of the shortest covering window, or -1 if none (full enumeration).
def brute_len(s, t):
    best = -1
    n = len(s)
    for i in range(n):
        for j in range(i, n):
            if covers(s[i : j + 1], t) and (best == -1 or j - i + 1 < best):
                best = j - i + 1
    return best


# Several shortest windows may tie, so validate the contract instead of one exact string.
def check_min_window(s, t):
    got = minWindow(s, t)
    expected = brute_len(s, t)
    if expected == -1:
        assert got == "", f"s={s!r} t={t!r}: no window exists"
        return
    assert len(got) == expected, f"s={s!r} t={t!r}: got {got!r}, shortest length is {expected}"
    assert got in s, f"s={s!r} t={t!r}: {got!r} is not a substring of s"
    assert covers(got, t), f"s={s!r} t={t!r}: {got!r} does not cover t"


def test_examples():
    assert minWindow("ADOBECODEBANC", "ABC") == "BANC"
    assert minWindow("a", "a") == "a"
    assert minWindow("a", "aa") == ""


@pytest.mark.parametrize(
    "s, t, want",
    [
        ("aa", "aa", "aa"),
        ("abaab", "aa", "aa"),
        ("ab", "abc", ""),
        ("abcdef", "xyz", ""),
        ("abc", "cba", "abc"),
        ("abcxxxx", "abc", "abc"),
        ("xxxxabc", "abc", "abc"),
        ("aAbB", "AB", "AbB"),
        ("xxyxx", "y", "y"),
    ],
    ids=[
        "t has duplicate characters, whole string",
        "t has duplicate characters, inside s",
        "t longer than s",
        "t has a character s lacks",
        "whole string is the window",
        "window at the very start",
        "window at the very end",
        "case-sensitive",
        "single character t",
    ],
)
def test_edge_cases(s, t, want):
    assert minWindow(s, t) == want


def test_duplicate_characters_in_t_contract():
    check_min_window("bbaac", "aab")


def test_randomized():
    for _ in range(300):
        s = rand_string(rand_int(1, 25), "a", "d")
        t = rand_string(rand_int(1, 6), "a", "d")
        check_min_window(s, t)


def test_large_input():
    # |s| = 10^5 of lowercase filler (a..x). |t| = 50 uppercase letters (A..J) with repeats.
    # t's letters appear spread over 5000 characters near the start, and again as one compact
    # shuffled 50-character block at index 60000. That block is the only window of length 50.
    n, m = 100_000, 50
    gen = random.Random(8080)
    s = [chr(ord("a") + gen.randrange(24)) for _ in range(n)]
    t = [chr(ord("A") + gen.randrange(10)) for _ in range(m)]
    for i in range(m):
        s[10_000 + 100 * i] = t[i]
    block = t[:]
    gen.shuffle(block)
    s[60_000 : 60_000 + m] = block
    s = "".join(s)
    t = "".join(t)
    block = "".join(block)
    with assert_fast(2.0):
        got = minWindow(s, t)
    assert got == block
