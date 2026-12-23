import pytest

from valid_palindrome import isPalindrome
from dsa_helpers import rand_int


def brute(s):
    t = [c.lower() for c in s if c.isalnum()]
    return t == t[::-1]


def test_examples():
    assert isPalindrome("A man, a plan, a canal: Panama") is True
    assert isPalindrome("race a car") is False
    assert isPalindrome(" ") is True


@pytest.mark.parametrize(
    "s, want",
    [
        ("", True),
        (".,!?;", True),
        ("a", True),
        ("0P", False),
        ("12321", True),
        ("12345", False),
        ("Aa", True),
        ("Madam, I'm Adam!", True),
        ("ab,.;ba!c", False),
        ("  -- a b a --  ", True),
    ],
    ids=[
        "empty string",
        "only punctuation",
        "single character",
        "digit and letter must not match",
        "digits",
        "digits, not a palindrome",
        "case-insensitive",
        "mixed punctuation",
        "punctuation hides a mismatch",
        "leading and trailing junk",
    ],
)
def test_edge_cases(s, want):
    assert isPalindrome(s) is want


def test_randomized():
    alphabet = "abAB01 ,.:-"
    for _ in range(400):
        s = "".join(alphabet[rand_int(0, len(alphabet) - 1)] for _ in range(rand_int(0, 12)))
        assert isPalindrome(s) is brute(s), f"s={s!r}"
