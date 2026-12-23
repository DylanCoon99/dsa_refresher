from palindromic_substrings import countSubstrings
from dsa_helpers import rand_int, rand_string, assert_fast


def brute(s):
    count = 0
    for i in range(len(s)):
        for length in range(1, len(s) - i + 1):
            t = s[i:i + length]
            if t == t[::-1]:
                count += 1
    return count


def test_examples():
    assert countSubstrings("abc") == 3
    assert countSubstrings("aaa") == 6
    assert countSubstrings("abba") == 6


def test_single_character():
    assert countSubstrings("a") == 1


def test_two_characters():
    assert countSubstrings("aa") == 3
    assert countSubstrings("ab") == 2


def test_even_and_odd_centers_together():
    assert countSubstrings("abab") == 6
    assert countSubstrings("aabaa") == 9


def test_all_the_same_character():
    assert countSubstrings("aaaa") == 10
    assert countSubstrings("aaaaaa") == 21


def test_no_repeated_characters():
    assert countSubstrings("abcdef") == 6


def test_randomized_vs_brute_force():
    for trial in range(300):
        s = rand_string(rand_int(1, 30), "a", "b" if trial % 2 == 0 else "c")
        assert countSubstrings(s) == brute(s), f"s={s!r}"


def test_large_input():
    # 'a' * 4000: every substring is a palindrome, so the answer is n(n+1)/2 = 8002000.
    # Expanding around each of the 8000 centers is ~8*10^6 steps; checking every substring is
    # ~8*10^6 slices, each up to 4000 characters.
    s = "a" * 4000
    with assert_fast(2.0):
        got = countSubstrings(s)
    assert got == 8_002_000
