import pytest

from dsa_helpers import assert_fast, rand_int, rand_string
from word_break import wordBreak


# Plain recursion: try every dictionary word at the current position. Fine for tiny inputs.
def brute(s, pos, words):
    if pos == len(s):
        return True
    return any(s.startswith(w, pos) and brute(s, pos + len(w), words) for w in words)


def test_examples():
    assert wordBreak("leetcode", ["leet", "code"]) is True
    assert wordBreak("applepenapple", ["apple", "pen"]) is True
    assert wordBreak("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False


@pytest.mark.parametrize(
    "s, words, expected",
    [
        ("aaaa", ["a"], True),  # a word is reused
        ("abababab", ["ab"], True),
        ("abc", ["a", "b"], False),  # no split exists
        ("abc", ["ab", "bc"], False),
        ("a", ["b"], False),
        ("cars", ["car", "ca", "rs"], True),  # a greedy longest-prefix choice fails
        ("aaaaaaa", ["aaaa", "aaa"], True),
        ("hello", ["hello", "he"], True),  # the whole string is one word
        ("ab", ["abc"], False),  # a dictionary word longer than s
        ("abcd", ["ab", "abc", "cd"], True),  # a split exists only with the shorter word first
        ("xyz", ["q", "xyz", "zz"], True),  # unused words do not matter
    ],
    ids=[
        "word reused",
        "word reused, ab",
        "no split, a b",
        "no split, ab bc",
        "no split, single char",
        "greedy fails, cars",
        "greedy fails, aaaaaaa",
        "whole string is one word",
        "word longer than s",
        "shorter word first",
        "unused words",
    ],
)
def test_edge_cases(s, words, expected):
    assert wordBreak(s, words) is expected


def test_randomized_vs_brute_force():
    for _ in range(400):
        s = rand_string(rand_int(1, 12), "a", "b")
        words = [rand_string(rand_int(1, 4), "a", "b") for _ in range(rand_int(1, 4))]
        assert wordBreak(s, list(words)) is brute(s, 0, words), f"s={s!r} words={words}"


def test_large_input():
    words = ["a" * k for k in range(1, 11)]  # {"a", "aa", ..., "a" x 10}
    # 150 a's then a 'b': nothing matches the 'b', so the answer is false, but a cache-free recursion
    # tries every composition of 150 into parts of size 1..10 first (exponentially many).
    with assert_fast(2.0):
        got = wordBreak("a" * 150 + "b", words)
    assert got is False
    # 150 a's alone can be split, so the answer is true.
    with assert_fast(2.0):
        got = wordBreak("a" * 150, words)
    assert got is True
