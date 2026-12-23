import pytest

from dsa_helpers import assert_fast, rand_int, rand_string
from edit_distance import minDistance


# Cache-free recursion over the last characters. Exponential, fine for strings of length <= 6.
def brute(a, b, i, j):
    if i == 0:
        return j
    if j == 0:
        return i
    if a[i - 1] == b[j - 1]:
        return brute(a, b, i - 1, j - 1)
    return 1 + min(brute(a, b, i - 1, j - 1), brute(a, b, i - 1, j), brute(a, b, i, j - 1))


def alternating(pair, n):
    return "".join(pair[i % 2] for i in range(n))


def test_examples():
    assert minDistance("horse", "ros") == 3
    assert minDistance("intention", "execution") == 5
    assert minDistance("", "abc") == 3


@pytest.mark.parametrize(
    "w1, w2, expected",
    [
        ("", "", 0),
        ("abc", "", 3),
        ("", "abcd", 4),
        ("same", "same", 0),
        ("a", "a", 0),
        ("aaa", "bbb", 3),
        ("abc", "xyz", 3),
        ("abc", "abxc", 1),  # insert
        ("abxc", "abc", 1),  # delete
        ("abc", "abd", 1),  # replace
        ("kitten", "sitting", 3),
        ("sunday", "saturday", 3),
    ],
    ids=[
        "both empty",
        "word2 empty",
        "word1 empty",
        "identical",
        "identical single char",
        "full replace 1",
        "full replace 2",
        "one insert",
        "one delete",
        "one replace",
        "kitten sitting",
        "sunday saturday",
    ],
)
def test_edge_cases(w1, w2, expected):
    assert minDistance(w1, w2) == expected


def test_symmetric():
    assert minDistance("horse", "ros") == minDistance("ros", "horse")


def test_randomized_vs_brute_force():
    for _ in range(300):
        a = rand_string(rand_int(0, 6), "a", chr(ord("a") + rand_int(1, 3)))
        b = rand_string(rand_int(0, 6), "a", chr(ord("a") + rand_int(1, 3)))
        assert minDistance(a, b) == brute(a, b, len(a), len(b)), f"a={a!r} b={b!r}"


def test_large_input():
    # (ab)^250 vs (ba)^250: delete the leading 'a' and append an 'a'. The strings have equal length and
    # differ in every position, so one operation is impossible; the answer is 2.
    a, b = alternating("ab", 500), alternating("ba", 500)
    with assert_fast(2.0):
        got = minDistance(a, b)
    assert got == 2
    # No common character: replace every position.
    with assert_fast(2.0):
        got = minDistance("a" * 500, "b" * 500)
    assert got == 500
    # a^500 vs a^250 b^250: keep 250 a's, replace 250.
    with assert_fast(2.0):
        got = minDistance("a" * 500, "a" * 250 + "b" * 250)
    assert got == 250
