import random

import pytest

from window_template import longestValidWindow
from dsa_helpers import rand_int, rand_string, assert_fast


# The three monotone predicates used throughout. They ignore zero-count keys.
def at_most_two_distinct(freq, window_len):
    return sum(1 for v in freq.values() if v > 0) <= 2


def no_repeats(freq, window_len):
    return all(v <= 1 for v in freq.values())


def one_change_from_uniform(freq, window_len):
    return window_len - max(freq.values(), default=0) <= 1


# Obviously-correct reference: build every substring's frequency dict from scratch.
def brute(s, is_valid):
    best = 0
    n = len(s)
    for i in range(n):
        for j in range(i, n):
            f = {}
            for ch in s[i : j + 1]:
                f[ch] = f.get(ch, 0) + 1
            if is_valid(f, j - i + 1):
                best = max(best, j - i + 1)
    return best


def test_examples():
    assert longestValidWindow("eceba", at_most_two_distinct) == 3
    assert longestValidWindow("abcabcbb", no_repeats) == 3
    assert longestValidWindow("aaabb", one_change_from_uniform) == 4


@pytest.mark.parametrize(
    "s, is_valid, want",
    [
        ("", at_most_two_distinct, 0),
        ("", no_repeats, 0),
        ("", one_change_from_uniform, 0),
        ("a", at_most_two_distinct, 1),
        ("a", no_repeats, 1),
        ("abab", at_most_two_distinct, 4),
        ("aaaa", no_repeats, 1),
        ("aaaa", at_most_two_distinct, 4),
        ("aaaa", lambda freq, window_len: window_len <= 1, 1),
    ],
    ids=[
        "empty string, at most two distinct",
        "empty string, no repeats",
        "empty string, one change from uniform",
        "single character, at most two distinct",
        "single character, no repeats",
        "whole string valid",
        "all the same character, no repeats",
        "all the same character, at most two distinct",
        "only one-character windows are valid",
    ],
)
def test_edge_cases(s, is_valid, want):
    assert longestValidWindow(s, is_valid) == want


def test_randomized():
    for _ in range(300):
        s = rand_string(rand_int(0, 25), "a", "c")
        for name, pred in (
            ("at_most_two_distinct", at_most_two_distinct),
            ("no_repeats", no_repeats),
            ("one_change_from_uniform", one_change_from_uniform),
        ):
            assert longestValidWindow(s, pred) == brute(s, pred), f"s={s!r} predicate={name}"


def test_large_input():
    # 10^5 characters: random letters c..z around a 50000-long random a/b block that starts and ends
    # with "ab". Only a/b windows have <= 2 distinct characters for long, so the answer is the block
    # itself; re-scanning every window from scratch is O(n^2).
    n, block, start = 100_000, 50_000, 20_000
    gen = random.Random(777)
    s = [chr(ord("c") + gen.randrange(24)) for _ in range(n)]
    for i in range(start, start + block):
        s[i] = chr(ord("a") + gen.randrange(2))
    s[start], s[start + 1] = "a", "b"
    s[start + block - 2], s[start + block - 1] = "a", "b"
    s = "".join(s)
    with assert_fast(2.0):
        got = longestValidWindow(s, at_most_two_distinct)
    assert got == block
