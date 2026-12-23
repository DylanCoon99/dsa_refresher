import pytest

from valid_anagram import isAnagram
from dsa_helpers import rng, rand_int, rand_string


def test_examples():
    assert isAnagram("anagram", "nagaram") is True
    assert isAnagram("rat", "car") is False
    assert isAnagram("", "") is True


@pytest.mark.parametrize(
    "s, t, want",
    [
        ("ab", "abc", False),
        ("abc", "ab", False),
        ("a", "", False),
        ("aab", "abb", False),
        ("abb", "aab", False),
        ("", "", True),
        ("a", "a", True),
        ("a", "b", False),
        ("listen", "listen", True),
        ("listen", "netsil", True),
    ],
    ids=[
        "different lengths: ab vs abc",
        "different lengths: abc vs ab",
        "different lengths: a vs empty",
        "same letters, different counts: aab vs abb",
        "same letters, different counts: abb vs aab",
        "both empty",
        "single equal characters",
        "single different characters",
        "identical",
        "reversed",
    ],
)
def test_edge_cases(s, t, want):
    assert isAnagram(s, t) is want


def test_randomized():
    for _ in range(400):
        s = rand_string(rand_int(0, 8), "a", "d")
        if rand_int(0, 1) == 0:
            chars = list(s)
            rng().shuffle(chars)
            if rand_int(0, 3) == 0 and chars:
                chars[rand_int(0, len(chars) - 1)] = chr(ord("a") + rand_int(0, 3))
            t = "".join(chars)
        else:
            t = rand_string(rand_int(0, 8), "a", "d")
        want = sorted(s) == sorted(t)
        assert isAnagram(s, t) is want, f"s={s!r}, t={t!r}"
