from longest_palindromic_substring import longestPalindrome
from dsa_helpers import rand_int, rand_string, assert_fast


def is_pal(t):
    return t == t[::-1]


def brute_max(s):
    best = 0
    for i in range(len(s)):
        for length in range(best + 1, len(s) - i + 1):
            if is_pal(s[i:i + length]):
                best = length
    return best


# Checks the three properties of a valid answer.
def check_valid(s, got, expected_len):
    assert isinstance(got, str), f"expected a str, got {got!r}"
    assert len(got) == expected_len, f"wrong length for s={s!r}: got {got!r}"
    assert got in s, f"{got!r} is not a substring of {s!r}"
    assert is_pal(got), f"{got!r} is not a palindrome"


def test_examples():
    assert longestPalindrome("babad") in ("bab", "aba")
    assert longestPalindrome("cbbd") == "bb"
    assert longestPalindrome("a") == "a"


def test_single_character():
    assert longestPalindrome("z") == "z"


def test_no_repeated_characters_any_single_character():
    check_valid("abcd", longestPalindrome("abcd"), 1)


def test_even_length_palindromes():
    assert longestPalindrome("abba") == "abba"
    assert longestPalindrome("xabbay") == "abba"
    assert longestPalindrome("cbbd") == "bb"


def test_odd_length_palindrome_in_the_middle():
    assert longestPalindrome("xyracecarz") == "racecar"


def test_all_the_same_character():
    assert longestPalindrome("aaaa") == "aaaa"
    assert longestPalindrome("aaaaa") == "aaaaa"


def test_palindrome_at_the_start_and_at_the_end():
    assert longestPalindrome("abacdefg") == "aba"
    assert longestPalindrome("defgaba") == "aba"


def test_randomized_vs_brute_force():
    for trial in range(300):
        s = rand_string(rand_int(1, 30), "a", "b" if trial % 2 == 0 else "c")
        check_valid(s, longestPalindrome(s), brute_max(s))


def test_large_input():
    # 'a' * 4000: the whole string is the answer. Expanding around each of the 8000 centers is
    # ~8*10^6 steps; checking every substring is ~8*10^6 slices, each up to 4000 characters.
    s = "a" * 4000
    with assert_fast(2.0):
        got = longestPalindrome(s)
    assert got == s
