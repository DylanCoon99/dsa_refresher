import pytest

from strstr_kmp import strStr
from dsa_helpers import rand_int, rand_string, assert_fast


# Oracle: the built-in str.find is fine here; only the solution is asked not to use it.
def naive_str(h, n):
    if not n:
        return 0
    if len(n) > len(h):
        return -1
    return h.find(n)


def test_examples():
    assert strStr("sadbutsad", "sad") == 0
    assert strStr("leetcode", "leeto") == -1
    assert strStr("abc", "c") == 2


@pytest.mark.parametrize(
    "haystack, needle, expected",
    [
        ("abcab", "abcab", 0),
        ("a", "a", 0),
        ("ab", "abc", -1),
        ("", "a", -1),
        ("abc", "", 0),
        ("", "", 0),
        ("aaaaab", "aab", 3),
        ("mississippi", "pi", 9),
        ("aabaaabaaac", "aaac", 7),
        ("abababc", "ababc", 2),
        ("abababab", "bab", 1),
        ("abcabc", "abd", -1),
    ],
    ids=[
        "needle equals haystack",
        "single equal character",
        "needle longer than haystack",
        "empty haystack, non-empty needle",
        "empty needle",
        "both empty",
        "match at the end: aab",
        "match at the end: pi",
        "near misses before the real match: aaac",
        "near misses before the real match: ababc",
        "first of several matches",
        "absent",
    ],
)
def test_edge_cases(haystack, needle, expected):
    assert strStr(haystack, needle) == expected


def test_randomized_vs_naive():
    for _ in range(500):
        h = rand_string(rand_int(0, 30), "a", "b")
        n = rand_string(rand_int(0, 6), "a", "b")
        assert strStr(h, n) == naive_str(h, n), f"haystack={h!r} needle={n!r}"


# |needle| = 300000. Matching from every start index does ~1.5*10^11 character comparisons, and
# even comparing a slice per start index copies and compares ~1.5*10^11 bytes.
N = 800_000
M = 300_000


def test_large_no_match():
    haystack = "a" * N
    needle = "a" * (M - 1) + "b"
    with assert_fast(2.0):
        got = strStr(haystack, needle)
    assert got == -1


def test_large_match_only_at_the_very_end():
    haystack = "a" * N + "b"
    needle = "a" * (M - 1) + "b"
    with assert_fast(2.0):
        got = strStr(haystack, needle)
    assert got == N - (M - 1)
