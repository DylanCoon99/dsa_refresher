import pytest

from distinct_subsequences import numDistinct
from dsa_helpers import assert_fast, rand_int, rand_string


# Cache-free recursion over (i, j): either skip s[i], or (if it matches t[j]) use it. Exponential, tiny inputs only.
def brute(s, t, i=0, j=0):
    if j == len(t):
        return 1
    if i == len(s):
        return 0
    r = brute(s, t, i + 1, j)
    if s[i] == t[j]:
        r += brute(s, t, i + 1, j + 1)
    return r


def test_examples():
    assert numDistinct("rabbbit", "rabbit") == 3
    assert numDistinct("babgbag", "bag") == 5
    assert numDistinct("abc", "") == 1


@pytest.mark.parametrize(
    "s, t, expected",
    [
        ("", "", 1),
        ("abc", "", 1),
        ("ab", "abc", 0),
        ("", "a", 0),
        ("abc", "abc", 1),
        ("aaaa", "b", 0),
        ("ba", "ab", 0),
        ("aaaaa", "aa", 10),
        ("a" * 30, "a" * 15, 155117520),  # C(30, 15)
        ("a" * 1000, "a", 1000),
    ],
    ids=[
        "both empty",
        "t empty",
        "t longer than s",
        "s empty",
        "identical strings",
        "character absent from s",
        "order matters",
        "all the same letter",
        "C(30, 15)",
        "a x 1000, t = a",
    ],
)
def test_edge_cases(s, t, expected):
    assert numDistinct(s, t) == expected


def test_randomized_vs_brute_force():
    for _ in range(400):
        s = rand_string(rand_int(0, 12), "a", "b")
        t = rand_string(rand_int(0, 5), "a", "b")
        assert numDistinct(s, t) == brute(s, t), f"s={s!r} t={t!r}"


def test_large_input():
    # t's last character 'c' never occurs in s, so the answer is 0, but the counts for the "a" prefix of t
    # grow like C(500, 250) (about 1e149) and plain recursion would explore that many paths.
    s, t = "a" * 500 + "b", "a" * 250 + "c"
    with assert_fast(2.0):
        got = numDistinct(s, t)
    assert got == 0
