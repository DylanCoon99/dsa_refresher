import pytest

from kmp import kmpSearch, prefixFunction
from dsa_helpers import rand_int, rand_string, assert_fast


# Oracles: the built-in str.find is fine here; only the solution is asked not to use it.
def naive_search(text, pattern):
    out = []
    if not pattern or len(pattern) > len(text):
        return out
    i = text.find(pattern)
    while i != -1:
        out.append(i)
        i = text.find(pattern, i + 1)
    return out


def naive_pi(s):
    pi = [0] * len(s)
    for i in range(len(s)):
        for k in range(i, 0, -1):  # candidate border length k < i + 1
            if s[:k] == s[i + 1 - k:i + 1]:
                pi[i] = k
                break
    return pi


def test_examples():
    assert prefixFunction("aabaaab") == [0, 1, 0, 1, 2, 2, 3]
    assert kmpSearch("aaaa", "aa") == [0, 1, 2]
    assert kmpSearch("abc", "abcd") == []


@pytest.mark.parametrize(
    "s, expected",
    [
        ("", []),
        ("a", [0]),
        ("abcd", [0, 0, 0, 0]),
        ("aaaaa", [0, 1, 2, 3, 4]),
        ("abcabcd", [0, 0, 0, 1, 2, 3, 0]),
        ("aabaabaaa", [0, 1, 0, 1, 2, 3, 4, 5, 2]),
    ],
    ids=[
        "empty",
        "single character",
        "no borders",
        "all the same character",
        "falls back one step",
        "falls back more than one step",
    ],
)
def test_prefix_function(s, expected):
    assert prefixFunction(s) == expected


@pytest.mark.parametrize(
    "text, pattern, expected",
    [
        ("abc", "", []),
        ("", "", []),
        ("", "a", []),
        ("abcab", "abcab", [0]),
        ("ab", "abab", []),
        ("aaaa", "aa", [0, 1, 2]),
        ("abababa", "aba", [0, 2, 4]),
        ("aabaaabaaac", "aaac", [7]),
        ("abcabc", "abd", []),
    ],
    ids=[
        "empty pattern returns nothing",
        "empty text and empty pattern",
        "empty text",
        "pattern equals text",
        "pattern longer than text",
        "overlapping matches: aa in aaaa",
        "overlapping matches: aba in abababa",
        "a match at the very end after a near miss",
        "no match",
    ],
)
def test_search_edge_cases(text, pattern, expected):
    assert kmpSearch(text, pattern) == expected


def test_randomized_vs_naive():
    for _ in range(500):
        text = rand_string(rand_int(0, 40), "a", "b")
        pat = rand_string(rand_int(0, 6), "a", "b")
        assert kmpSearch(text, pat) == naive_search(text, pat), f"text={text!r} pattern={pat!r}"
        assert prefixFunction(text) == naive_pi(text), f"s={text!r}"


# text = a^800000 and (where there is a pattern) |pattern| = 300000. Matching from every start
# index does ~1.5*10^11 character comparisons, and even comparing a slice per start index copies
# and compares ~1.5*10^11 bytes.
N = 800_000
M = 300_000


def test_large_pattern_never_matches():
    text = "a" * N
    pat = "a" * (M - 1) + "b"
    with assert_fast(2.0):
        got = kmpSearch(text, pat)
    assert got == []


def test_large_pattern_matches_at_every_position():
    text = "a" * N
    pat = "a" * M
    with assert_fast(2.0):
        got = kmpSearch(text, pat)
    assert len(got) == N - M + 1
    bad = next((i for i, v in enumerate(got) if v != i), -1)
    assert bad == -1, f"first wrong entry at index {bad}"


def test_large_prefix_function_of_all_a():
    text = "a" * N
    with assert_fast(2.0):
        pi = prefixFunction(text)
    assert len(pi) == N
    bad = next((i for i, v in enumerate(pi) if v != i), -1)
    assert bad == -1, f"first wrong entry at index {bad}"
