import random

import pytest

from char_replacement import characterReplacement
from dsa_helpers import rand_int, rand_string, assert_fast


# O(n^2 * 26): count every substring's letters from scratch.
def brute(s, k):
    best = 0
    n = len(s)
    for i in range(n):
        for j in range(i, n):
            counts = {}
            for ch in s[i : j + 1]:
                counts[ch] = counts.get(ch, 0) + 1
            if (j - i + 1) - max(counts.values()) <= k:
                best = max(best, j - i + 1)
    return best


def test_examples():
    assert characterReplacement("ABAB", 2) == 4
    assert characterReplacement("AABABBA", 1) == 4
    assert characterReplacement("ABC", 0) == 1


@pytest.mark.parametrize(
    "s, k, want",
    [
        ("A", 0, 1),
        ("A", 1, 1),
        ("AABBBCCDDDDE", 0, 4),
        ("ABCDEF", 0, 1),
        ("ABCDE", 5, 5),
        ("ABCDE", 3, 4),
        ("AB", 2, 2),
        ("ZZZZ", 2, 4),
        ("ABCDXXXY", 1, 4),
    ],
    ids=[
        "single character, k = 0",
        "single character, k = 1",
        "k = 0 is the longest run",
        "k = 0, all distinct",
        "k = n makes the whole string valid",
        "k < n, one letter short of the whole string",
        "k = n, two letters",
        "all the same letter",
        "best window is at the end",
    ],
)
def test_edge_cases(s, k, want):
    assert characterReplacement(s, k) == want


def test_randomized():
    for _ in range(300):
        n = rand_int(1, 30)
        s = rand_string(n, "A", "C" if rand_int(0, 1) else "F")
        k = rand_int(0, n)
        assert characterReplacement(s, k) == brute(s, k), f"s={s!r} k={k}"


def test_large_input():
    # 10^5 letters: B..Z at random, except a run of 40000 'A' in the middle. With k = 5000 the run
    # plus 5000 of its (non-A) neighbours is the best window, 45000 long; no other letter reaches that.
    n, k = 100_000, 5000
    gen = random.Random(99)
    s = [chr(ord("B") + gen.randrange(25)) for _ in range(n)]
    s[30_000:70_000] = ["A"] * 40_000
    s = "".join(s)
    with assert_fast(2.0):
        got = characterReplacement(s, k)
    assert got == 45_000
