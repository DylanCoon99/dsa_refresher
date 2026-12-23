import random

import pytest

from permutation_in_string import checkInclusion
from dsa_helpers import rand_int, rand_string, assert_fast


# Sort every window of the right length and compare it with the sorted s1.
def brute(s1, s2):
    if len(s1) > len(s2):
        return False
    key = sorted(s1)
    return any(sorted(s2[i : i + len(s1)]) == key for i in range(len(s2) - len(s1) + 1))


def test_examples():
    assert checkInclusion("ab", "eidbaooo") is True
    assert checkInclusion("ab", "eidboaoo") is False
    assert checkInclusion("abc", "abc") is True


@pytest.mark.parametrize(
    "s1, s2, want",
    [
        ("abcd", "abc", False),
        ("hello", "hello", True),
        ("hello", "olleh", True),
        ("abc", "abd", False),
        ("abc", "cabxyz", True),
        ("abc", "xyzzycba", True),
        ("a", "a", True),
        ("a", "b", False),
        ("a", "xyza", True),
        ("aab", "abbab", False),
        ("aab", "abbaab", True),
    ],
    ids=[
        "s1 longer than s2",
        "s1 equals s2",
        "s2 is a rearrangement of s1",
        "same length, different letters",
        "match at the very start",
        "match at the very end",
        "single letters, equal",
        "single letters, different",
        "single letter at the end",
        "counts matter: not enough a's together",
        "counts matter: enough a's together",
    ],
)
def test_edge_cases(s1, s2, want):
    assert checkInclusion(s1, s2) is want


def test_randomized():
    for _ in range(400):
        s1 = rand_string(rand_int(1, 6), "a", "c")
        s2 = rand_string(rand_int(1, 20), "a", "c")
        assert checkInclusion(s1, s2) is brute(s1, s2), f"s1={s1!r} s2={s2!r}"


# |s1| = 5000 over a..m, |s2| = 10^5 over a..m (plus planted 'z'). Sorting every window is
# ~10^5 * 5000 log 5000.
def _large_inputs(match):
    m, n = 5000, 100_000
    gen = random.Random(555)
    s1 = "".join(chr(ord("a") + gen.randrange(13)) for _ in range(m))
    if match:
        # Random a..m filler (no 'z') followed by a shuffled copy of s1.
        filler = "".join(chr(ord("a") + gen.randrange(13)) for _ in range(n - m))
        tail = list(s1)
        gen.shuffle(tail)
        return s1, filler + "".join(tail)
    # A 'z' every 4000 characters sits in every length-5000 window, and s1 has no 'z'.
    s2 = [chr(ord("a") + gen.randrange(13)) for _ in range(n)]
    for i in range(0, n, 4000):
        s2[i] = "z"
    return s1, "".join(s2)


@pytest.mark.parametrize(
    "match, want",
    [(False, False), (True, True)],
    ids=["no match", "match only at the very end"],
)
def test_large_input(match, want):
    s1, s2 = _large_inputs(match)
    with assert_fast(2.0):
        got = checkInclusion(s1, s2)
    assert got is want
