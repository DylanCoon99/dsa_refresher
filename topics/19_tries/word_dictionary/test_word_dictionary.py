from word_dictionary import WordDictionary
from dsa_helpers import rand_int, rand_string, assert_fast


# Obviously-correct reference: scan every word.
def brute_match(word, pattern):
    return len(word) == len(pattern) and all(p == "." or p == c for p, c in zip(pattern, word))


def brute_search(words, pattern):
    return any(brute_match(w, pattern) for w in words)


def make(words):
    d = WordDictionary()
    for w in words:
        d.addWord(w)
    return d


def test_examples():
    d = make(["bad", "dad", "mad"])
    assert not d.search("pad")
    assert d.search("bad")
    assert d.search(".ad")
    assert d.search("b..")


def test_empty_dictionary():
    d = WordDictionary()
    assert not d.search("a")
    assert not d.search(".")


def test_all_dots():
    d = make(["abc"])
    assert d.search("...")
    assert not d.search("..")
    assert not d.search("....")
    d.addWord("z")
    assert d.search(".")


def test_dots_longer_than_any_word():
    d = make(["ab", "abc"])
    assert not d.search("....")
    assert not d.search(".....")
    assert not d.search("ab...")


def test_dot_at_the_end():
    d = make(["cat"])
    assert d.search("ca.")
    assert not d.search("ba.")
    assert not d.search("c.")
    assert not d.search("cat.")


def test_dot_at_the_start():
    d = make(["cat"])
    assert d.search(".at")
    assert not d.search(".ar")


def test_mixed_literals_and_dots():
    d = make(["abcde", "abxde", "zzzzz"])
    assert d.search("a.c.e")
    assert d.search(".b.d.")
    assert d.search("a..de")
    assert not d.search("a.c.f")
    assert not d.search("a.cxe")
    assert d.search("zz.zz")
    assert not d.search("zy.zz")


def test_right_branch_is_found_after_a_wrong_one():
    # '.' must try every child, not just the first.
    d = make(["aab", "abb", "acc"])
    assert d.search(".cc")
    assert d.search("a.c")
    assert not d.search(".ca")
    assert d.search(".bb")


def test_stored_prefix_is_not_a_match_for_a_longer_pattern_or_the_reverse():
    d = make(["app", "apple"])
    assert d.search("app")
    assert d.search("a.p.e")
    assert not d.search("appl")
    assert not d.search("a.pl")
    assert not d.search("ap")


def test_adding_twice_and_single_letter_words():
    d = make(["a", "a"])
    assert d.search("a")
    assert d.search(".")
    assert not d.search("b")


def test_independent_dictionaries_do_not_share_state():
    first = make(["shared"])
    second = WordDictionary()
    assert not second.search("shared")
    assert not second.search("......")
    assert first.search("......")


def test_randomized_vs_brute_force():
    for _ in range(300):
        words = [rand_string(rand_int(1, 5), "a", "c") for _ in range(rand_int(0, 12))]
        d = make(words)
        for _ in range(30):
            p = [c if rand_int(0, 2) != 0 else "." for c in rand_string(rand_int(1, 6), "a", "c")]
            p = "".join(p)
            assert d.search(p) == brute_search(words, p), f"words={words!r} pattern={p!r}"


def test_large_input():
    # 2*10^4 random words of length 3-5 over 'a'..'y', then 2*10^4 patterns of length 3-5 with a
    # mix of dots. The expected answer is known by construction (no dictionary scan):
    #  - "hit" patterns are an added word with some positions replaced by '.', so they match;
    #  - "miss" patterns put the letter 'z' (never in any word) at position 0 or 1.
    # Scanning every word for every pattern costs about 4*10^8 length checks plus character compares.
    n = 20_000
    words = [rand_string(rand_int(3, 5), "a", "y") for _ in range(n)]
    patterns, want = [], []
    for k in range(n):
        if k % 2 == 0:
            p = "".join("." if rand_int(0, 1) == 0 else c for c in words[rand_int(0, n - 1)])
            want.append(True)
        else:
            chars = ["."] * rand_int(3, 5)
            chars[rand_int(0, 1)] = "z"
            p = "".join(chars)
            want.append(False)
        patterns.append(p)
    d = make(words)
    with assert_fast(2.0):
        got = [d.search(p) for p in patterns]
    bad = sum(1 for g, w in zip(got, want) if bool(g) != w)
    assert bad == 0, f"{bad} of {n} patterns were answered wrongly"
