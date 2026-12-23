import pytest

from dsa_helpers import assert_fast, rand_int, rand_string
from lcs import lcsMemo, lcsTab

both = pytest.mark.parametrize("fn", [lcsMemo, lcsTab], ids=["memo", "tab"])


def is_subsequence(s, t):
    k = 0
    for c in t:
        if k < len(s) and s[k] == c:
            k += 1
    return k == len(s)


# Try every subsequence of a (2^|a| masks) and keep the longest one that is also a subsequence of b.
def brute(a, b):
    n = len(a)
    best = 0
    for mask in range(1 << n):
        s = "".join(a[i] for i in range(n) if mask >> i & 1)
        if len(s) > best and is_subsequence(s, b):
            best = len(s)
    return best


def alternating(pair, n):
    return "".join(pair[i % 2] for i in range(n))


@both
def test_examples(fn):
    assert fn("abcde", "ace") == 3
    assert fn("abc", "abc") == 3
    assert fn("abc", "def") == 0


@both
@pytest.mark.parametrize(
    "a, b, expected",
    [
        ("", "", 0),
        ("", "abc", 0),
        ("abc", "", 0),
        ("dynamic", "dynamic", 7),
        ("aaaa", "aaaa", 4),
        ("aabb", "cccd", 0),
        ("ace", "abcde", 3),
        ("a", "bbbab", 1),
        ("aaaa", "aa", 2),
        ("abab", "baba", 3),
        ("abc", "cba", 1),
    ],
    ids=[
        "both empty",
        "a empty",
        "b empty",
        "identical words",
        "identical repeated letters",
        "no common characters",
        "a inside b",
        "single char inside b",
        "repeated letters",
        "abab vs baba",
        "reversed string",
    ],
)
def test_edge_cases(fn, a, b, expected):
    assert fn(a, b) == expected


def test_randomized_vs_brute_force():
    for _ in range(300):
        a = rand_string(rand_int(0, 10), "a", chr(ord("a") + rand_int(1, 4)))
        b = rand_string(rand_int(0, 10), "a", chr(ord("a") + rand_int(1, 4)))
        expected = brute(a, b)
        for name, fn in (("memo", lcsMemo), ("tab", lcsTab)):
            assert fn(a, b) == expected, f"{name}: a={a!r} b={b!r}"


# a^k c^k against b^k c^k: the only common characters are the c's, so the LCS is k. The a-vs-b part never
# matches, which makes the cache-free recursion explore about C(2k, k) states.
# (ab)^k against (ba)^k: both have length 2k. Dropping the first char of the first string and the last char of
# the second leaves the same 2k-1 characters, and the strings differ, so the LCS is 2k-1.
def test_large_input_tab():
    a, b = "a" * 400 + "c" * 400, "b" * 400 + "c" * 400
    with assert_fast(2.0):
        got = lcsTab(a, b)
    assert got == 400
    a, b = alternating("ab", 500), alternating("ba", 500)
    with assert_fast(2.0):
        got = lcsTab(a, b)
    assert got == 499


def test_large_input_memo():
    # |a| + |b| <= 450, so even a memo that uses two Python frames per level stays under the recursion limit.
    a, b = "a" * 112 + "c" * 112, "b" * 112 + "c" * 112
    with assert_fast(2.0):
        got = lcsMemo(a, b)
    assert got == 112
    a, b = alternating("ab", 225), alternating("ba", 225)
    with assert_fast(2.0):
        got = lcsMemo(a, b)
    assert got == 224
