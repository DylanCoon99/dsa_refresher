import random

import pytest

from longest_substring_no_repeat import lengthOfLongestSubstring
from dsa_helpers import rand_int, rand_string, assert_fast


# Every substring, with a fresh set each time.
def brute(s):
    best = 0
    n = len(s)
    for i in range(n):
        for j in range(i, n):
            if len(set(s[i : j + 1])) == j - i + 1:
                best = max(best, j - i + 1)
    return best


def test_examples():
    assert lengthOfLongestSubstring("abcabcbb") == 3
    assert lengthOfLongestSubstring("bbbbb") == 1
    assert lengthOfLongestSubstring("pwwkew") == 3


@pytest.mark.parametrize(
    "s, want",
    [
        ("", 0),
        (" ", 1),
        ("a", 1),
        ("abcdef", 6),
        ("abba", 2),
        ("tmmzuxt", 5),
        ("a b a!~ ", 5),
    ],
    ids=[
        "empty string",
        "a single space",
        "single character",
        "all distinct",
        "left pointer must never move backward",
        "repeat just outside the window",
        "spaces and symbols",
    ],
)
def test_edge_cases(s, want):
    assert lengthOfLongestSubstring(s) == want


def test_randomized():
    for _ in range(300):
        s = rand_string(rand_int(0, 30), "a", "e" if rand_int(0, 1) else "j")
        assert lengthOfLongestSubstring(s) == brute(s), f"s={s!r}"


def test_large_input():
    # 5*10^4 random printable characters (codes 32..126) with all 95 printable characters planted
    # in a shuffled run. 95 is the largest possible answer, and nothing random can beat or tie it
    # by accident.
    n = 50_000
    gen = random.Random(4242)
    s = [chr(gen.randint(32, 126)) for _ in range(n)]
    run = [chr(c) for c in range(32, 127)]
    gen.shuffle(run)
    s[20_000 : 20_000 + len(run)] = run
    s = "".join(s)
    with assert_fast(2.0):
        got = lengthOfLongestSubstring(s)
    assert got == 95
