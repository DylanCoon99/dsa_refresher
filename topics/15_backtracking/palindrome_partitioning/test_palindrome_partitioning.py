from palindrome_partitioning import partition
from dsa_helpers import rand_int, rand_string


# The pieces' order inside a split matters, so only the outer list is sorted.
def outer_sorted(splits):
    return sorted(splits)


def has_duplicates(splits):
    return len({tuple(s) for s in splits}) != len(splits)


# Every cut mask over the n-1 gaps (2^(n-1) of them); keep those whose pieces are all palindromes.
def brute(s):
    n = len(s)
    out = []
    for mask in range(1 << (n - 1)):
        pieces, cur = [], ""
        for i in range(n):
            cur += s[i]
            if i == n - 1 or mask >> i & 1:
                pieces.append(cur)
                cur = ""
        if all(p == p[::-1] for p in pieces):
            out.append(pieces)
    return out


def check_partition(s):
    got = partition(s)
    assert not has_duplicates(got), f"duplicate split for {s!r}"
    assert outer_sorted(got) == outer_sorted(brute(s)), f"partition({s!r})"


def test_examples():
    assert outer_sorted(partition("aab")) == [["a", "a", "b"], ["aa", "b"]]
    assert partition("a") == [["a"]]
    four = partition("aaaa")
    assert len(four) == 8
    assert not has_duplicates(four)


def test_single_character():
    assert partition("z") == [["z"]]


def test_aab():
    assert outer_sorted(partition("aab")) == [["a", "a", "b"], ["aa", "b"]]


def test_aaaa_has_8_partitions():
    got = partition("aaaa")
    assert len(got) == 8
    assert not has_duplicates(got)
    assert outer_sorted(got) == [
        ["a", "a", "a", "a"], ["a", "a", "aa"], ["a", "aa", "a"], ["a", "aaa"],
        ["aa", "a", "a"], ["aa", "aa"], ["aaa", "a"], ["aaaa"]]


def test_no_repeated_letters_only_single_characters():
    assert partition("abcd") == [["a", "b", "c", "d"]]


def test_order_inside_a_split_matters():
    assert outer_sorted(partition("abb")) == [["a", "b", "b"], ["a", "bb"]]


def test_whole_string_is_a_palindrome():
    check_partition("racecar")


def test_randomized_vs_brute_force():
    for _ in range(300):
        check_partition(rand_string(rand_int(1, 10), "a", "b"))
    for _ in range(100):
        check_partition(rand_string(rand_int(1, 8), "a", "c"))
