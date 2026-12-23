from itertools import permutations

import pytest

from alien_dictionary import alienOrder
from dsa_helpers import rand_int, rand_string, rng


def letters_of(words):
    return set("".join(words))


# Is `order` an arrangement of exactly the letters of `words` (each once) under which `words` is sorted?
def consistent(order, words):
    if not isinstance(order, str):
        return False
    if len(set(order)) != len(order) or set(order) != letters_of(words):
        return False  # duplicates, missing or extra letters
    rank = {c: i for i, c in enumerate(order)}
    for a, b in zip(words, words[1:]):
        k = 0
        while k < len(a) and k < len(b) and a[k] == b[k]:
            k += 1
        if k == len(a) or k == len(b):
            if len(a) > len(b):
                return False  # a longer word may not precede its own prefix
        elif rank[a[k]] >= rank[b[k]]:
            return False
    return True


# Brute force: try every arrangement of the letters.
def any_order_works(words):
    return any(consistent("".join(p), words) for p in permutations(sorted(letters_of(words))))


def expect_valid(words):
    got = alienOrder(words)
    assert consistent(got, words), f"got {got!r} for {words!r}"


def test_examples():
    expect_valid(["wrt", "wrf", "er", "ett", "rftt"])  # t < f, w < e, r < t, e < r
    # The only consistent order here is "zx".
    assert alienOrder(["z", "x"]) == "zx"


@pytest.mark.parametrize(
    "words, expected",
    [
        (["abc", "ab"], ""),
        (["z", "x", "z"], ""),
        (["ab", "bc", "ca", "ab"], ""),  # a < b, b < c, c < a from the three adjacent pairs
        (["q"], "q"),
        (["a", "b", "c", "d"], "abcd"),  # a < b, b < c, c < d from three adjacent pairs
    ],
    ids=[
        "inconsistent: a word precedes its own prefix",
        "inconsistent: a two-letter cycle",
        "inconsistent: a three-letter cycle",
        "a single one-letter word",
        "a chain of adjacent pairs forces a single order",
    ],
)
def test_exact_answers(words, expected):
    assert alienOrder(words) == expected


@pytest.mark.parametrize(
    "words, size",
    [
        (["ab", "abc"], 3),  # a prefix before the longer word is fine
        (["abcab"], 3),  # a single word: its letters in any order
        (["aa", "aa"], 1),  # equal adjacent words give no constraint
        (["zz", "zz"], 1),
        (["ab", "cd"], 4),  # only a < b is known; c and d appear but nothing orders them
        (["ac", "ad", "bxy"], 6),  # a letter that appears only later in a word is included
        (["abz", "bay"], 4),  # only the first difference between adjacent words counts
        (["za", "yb", "xc", "wd"], 8),  # z < y < x < w forced; a, b, c, d free but present
    ],
    ids=[
        "a prefix before the longer word is fine",
        "a single word: its letters in any order",
        "equal adjacent words give no constraint",
        "equal adjacent words of another letter",
        "letters with no constraints are still included",
        "a letter that appears only in a later part of a word is included",
        "only the first difference between adjacent words counts",
        "a long chain of constraints",
    ],
)
def test_valid_orders(words, size):
    got = alienOrder(words)
    assert len(got) == size, f"got {got!r} for {words!r}: expected {size} distinct letters"
    assert consistent(got, words), f"got {got!r} for {words!r}"


def test_randomized_vs_brute_force():
    for trial in range(300):
        k = rand_int(1, 5)
        words = [rand_string(rand_int(1, 3), "a", chr(ord("a") + k - 1)) for _ in range(rand_int(1, 6))]
        got = alienOrder(words)
        if any_order_works(words):
            assert consistent(got, words), f"trial {trial}, words = {words}, got {got!r}"
        else:
            assert got == "", f"trial {trial}, words = {words}: no order works, got {got!r}"


def test_randomized_sorted_dictionaries_are_always_solvable():
    # Sort random words by a random hidden alphabet; the answer must then be a valid order.
    for trial in range(200):
        k = rand_int(2, 8)
        alphabet = [chr(ord("a") + i) for i in range(k)]
        rng().shuffle(alphabet)
        rank = {c: i for i, c in enumerate(alphabet)}
        words = [rand_string(rand_int(1, 4), "a", chr(ord("a") + k - 1)) for _ in range(rand_int(1, 12))]
        words.sort(key=lambda w: [rank[c] for c in w])
        got = alienOrder(words)
        assert consistent(got, words), f"trial {trial}, hidden alphabet {''.join(alphabet)}, words = {words}, got {got!r}"
