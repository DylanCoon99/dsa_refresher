import pytest

from dsa_helpers import rand_int, rand_string
from partition_labels import partitionLabels


# A cut after position i is allowed iff no letter occurs both in s[0..i] and in s[i+1..].
# The pieces between all allowed cuts are the answer (the most pieces possible).
def brute(s):
    out = []
    start = 0
    for i in range(len(s)):
        if not set(s[: i + 1]) & set(s[i + 1 :]):
            out.append(i - start + 1)
            start = i + 1
    return out


def test_examples():
    assert partitionLabels("ababcbacadefegdehijhklij") == [9, 7, 8]
    assert partitionLabels("eccbbbbdec") == [10]
    assert partitionLabels("abc") == [1, 1, 1]


@pytest.mark.parametrize(
    "s, expected",
    [
        ("z", [1]),
        ("abcdefghijklmnopqrstuvwxyz", [1] * 26),  # all distinct gives all ones
        ("aaaaaaa", [7]),  # all the same letter gives one piece
        ("q" * 1000, [1000]),
        ("aabbcc", [2, 2, 2]),  # repeated letters stay together, runs separate
        ("aabbaacc", [6, 2]),
        ("abcda", [5]),  # first and last letter equal
        ("abcab", [5]),  # a late repeat merges earlier pieces
        ("abbac", [4, 1]),  # nested letters
    ],
    ids=[
        "single char",
        "all distinct",
        "all the same letter",
        "all the same letter, long",
        "runs separate",
        "runs with a repeated letter",
        "first and last letter equal",
        "a late repeat merges earlier pieces",
        "nested letters",
    ],
)
def test_edge_cases(s, expected):
    assert partitionLabels(s) == expected


def test_randomized_vs_brute_force():
    for trial in range(300):
        s = rand_string(rand_int(1, 14), "a", chr(ord("a") + rand_int(1, 7)))
        assert partitionLabels(s) == brute(s), f"trial {trial}: s={s!r}"
