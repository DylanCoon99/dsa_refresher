import pytest

from repeated_string_match import repeatedStringMatch
from dsa_helpers import rand_int, rand_string


def brute(a, b):
    # b can start inside the first copy, so it fits within ceil(|b|/|a|) + 1 copies if it fits at all.
    rep = ""
    for k in range(1, len(b) // len(a) + 3):
        rep += a
        if b in rep:
            return k
    return -1


def test_examples():
    assert repeatedStringMatch("abcd", "cdabcdab") == 3
    assert repeatedStringMatch("abc", "bc") == 1
    assert repeatedStringMatch("abc", "acb") == -1


@pytest.mark.parametrize(
    "a, b, expected",
    [
        ("abcd", "abcd", 1),
        ("abcd", "bc", 1),
        ("a", "a", 1),
        ("abc", "d", -1),
        ("abc", "cba", -1),
        ("a", "aab", -1),
        ("abcd", "cdabcdab", 3),
        ("abcd", "dab", 2),
        ("abc", "cabcabca", 4),
        ("ab", "ababab", 3),
        ("a", "aaaaa", 5),
        ("abab", "ababa", 2),
        ("ab", "aabb", -1),
    ],
    ids=[
        "b already inside a: equal",
        "b already inside a: in the middle",
        "b already inside a: one character",
        "impossible: missing character",
        "impossible: wrong order",
        "impossible: b has a character a lacks",
        "needs the boundary wrap: cdabcdab",
        "needs the boundary wrap: dab",
        "needs the boundary wrap: cabcabca",
        "exact multiple: ab x 3",
        "exact multiple: a x 5",
        "b longer than a, one more copy",
        "b longer than a but not a repetition",
    ],
)
def test_edge_cases(a, b, expected):
    assert repeatedStringMatch(a, b) == expected


def test_randomized_vs_brute_force():
    for trial in range(500):
        a = rand_string(rand_int(1, 5), "a", "b")
        if trial % 2 == 0:
            # Cut b out of a repeated string so that real matches are common.
            rep = ""
            while len(rep) < 30:
                rep += a
            start = rand_int(0, len(a) - 1)
            b = rep[start:start + rand_int(1, 14)]
            if trial % 4 == 0 and b:
                b = b[:-1] + ("b" if b[-1] == "a" else "a")
        else:
            b = rand_string(rand_int(1, 10), "a", "b")
        assert repeatedStringMatch(a, b) == brute(a, b), f"a={a!r} b={b!r}"
