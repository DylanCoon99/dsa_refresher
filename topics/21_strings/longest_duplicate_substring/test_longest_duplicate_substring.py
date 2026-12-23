import random

from longest_duplicate_substring import longestDupSubstring
from dsa_helpers import rand_int, rand_string, assert_fast


# Oracles: the built-in str.find is fine here; only the solution is asked to do better.
def has_dup(s, length):
    """True if s has a substring of this length that occurs at least twice (overlap allowed)."""
    return any(s.find(s[i:i + length], i + 1) != -1 for i in range(len(s) - length + 1))


def brute_len(s):
    for length in range(len(s), 0, -1):
        if has_dup(s, length):
            return length
    return 0


# The answer must occur at least twice in s and have the expected length.
def check_valid(s, got, expected_len):
    assert isinstance(got, str), f"expected a str, got {got!r}"
    assert len(got) == expected_len, \
        f"wrong length: got {got[:60]!r} ({len(got)}), expected length {expected_len}"
    if got:
        first = s.find(got)
        assert first != -1, f"{got[:60]!r} is not a substring of s"
        assert s.find(got, first + 1) != -1, f"{got[:60]!r} occurs only once"


def test_examples():
    assert longestDupSubstring("banana") == "ana"
    assert longestDupSubstring("abcd") == ""
    assert longestDupSubstring("aaaa") == "aaa"


def test_single_character():
    assert longestDupSubstring("a") == ""


def test_all_distinct_characters():
    assert longestDupSubstring("abcdefg") == ""


def test_overlapping_occurrences():
    assert longestDupSubstring("aaaa") == "aaa"
    assert longestDupSubstring("aa") == "a"
    assert longestDupSubstring("ababab") == "abab"


def test_non_overlapping_occurrences():
    assert longestDupSubstring("abcxabc") == "abc"


def test_the_answer_is_not_the_most_frequent_substring():
    # "abc" occurs three times, but "abcd" (twice) is longer.
    assert longestDupSubstring("abcdabcxabcdy") == "abcd"


def test_randomized_vs_brute_force():
    for trial in range(300):
        s = rand_string(rand_int(1, 60), "a", "b" if trial % 2 == 0 else "c")
        check_valid(s, longestDupSubstring(s), brute_len(s))


def test_large_input():
    # n = 20000 pseudo-random letters over {a, b}; the longest repeat has length 26 (checked two
    # independent ways: binary search over sets of substrings, and sorted suffixes with a common-prefix
    # scan). Comparing every pair of suffixes is ~2*10^8 pairs.
    g = random.Random(2024)
    s = "".join("ab"[g.randrange(2)] for _ in range(20_000))
    with assert_fast(2.0):
        got = longestDupSubstring(s)
    check_valid(s, got, 26)
