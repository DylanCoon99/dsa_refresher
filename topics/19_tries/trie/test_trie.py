from trie import Trie
from dsa_helpers import rand_int, rand_string, assert_fast


def test_examples():
    t = Trie()
    t.insert("apple")
    assert t.search("apple")
    assert not t.search("app")
    assert t.startsWith("app")
    t.insert("app")
    assert t.search("app")


def test_prefix_is_not_a_word_until_inserted():
    t = Trie()
    t.insert("car")
    assert t.search("car")
    assert not t.search("ca")
    assert not t.search("c")
    assert t.startsWith("ca")
    assert t.startsWith("c")
    assert t.startsWith("car")
    t.insert("ca")
    assert t.search("ca")
    assert t.search("car")


def test_longer_string_is_neither_word_nor_prefix():
    t = Trie()
    t.insert("car")
    assert not t.search("cart")
    assert not t.startsWith("cart")
    assert not t.search("cat")
    assert not t.startsWith("cat")


def test_starts_with_empty_prefix_after_an_insert():
    t = Trie()
    t.insert("z")
    assert t.startsWith("")
    assert not t.search("")


def test_inserting_the_same_word_twice():
    t = Trie()
    t.insert("dog")
    t.insert("dog")
    assert t.search("dog")
    assert t.startsWith("do")
    assert not t.search("do")


def test_the_empty_word():
    t = Trie()
    t.insert("abc")
    assert not t.search("")
    t.insert("")
    assert t.search("")
    assert t.search("abc")
    assert t.startsWith("")
    only_empty = Trie()
    only_empty.insert("")
    assert only_empty.search("")
    assert only_empty.startsWith("")
    assert not only_empty.search("a")
    assert not only_empty.startsWith("a")


def test_single_letters_and_the_full_alphabet():
    t = Trie()
    t.insert("a")
    t.insert("z")
    assert t.search("a")
    assert t.search("z")
    assert not t.search("m")
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    t.insert(alphabet)
    assert t.search(alphabet)
    assert t.startsWith(alphabet[:25])
    assert not t.search(alphabet[:25])


def test_words_sharing_prefixes():
    t = Trie()
    words = ["tea", "ten", "to", "inn", "in", "i"]
    for w in words:
        t.insert(w)
    for w in words:
        assert t.search(w), f"search({w!r}) should be True"
    for w in ["t", "te", "inne", "tex", "o", ""]:
        assert not t.search(w), f"search({w!r}) should be False"
    assert t.startsWith("te")
    assert t.startsWith("inn")
    assert not t.startsWith("tb")


def test_independent_tries_do_not_share_state():
    # Each Trie owns its own nodes (no class-level or default-argument storage).
    first = Trie()
    first.insert("shared")
    second = Trie()
    assert not second.search("shared")
    assert not second.startsWith("sh")
    second.insert("other")
    assert not first.search("other")


def test_randomized_vs_set():
    t = Trie()
    words = set()
    for _ in range(10_000):
        s = rand_string(rand_int(0, 5), "a", "c")
        op = rand_int(0, 2)
        if op == 0:
            t.insert(s)
            words.add(s)
        elif op == 1:
            assert t.search(s) == (s in words), f"search({s!r})"
        else:
            if s == "" and not words:
                continue  # startsWith("") on an empty trie is unspecified
            want = any(w.startswith(s) for w in words)
            assert t.startsWith(s) == want, f"startsWith({s!r})"


def test_large_input():
    # 3*10^4 random words of length 20 over {a, b}, then 3*10^4 queries (each asked as both search
    # and startsWith). A linear scan over the words is about 9*10^8 string comparisons. To keep the
    # trie a reasonable size (a 26-slot node is 26 references), the first 10 letters of every word
    # come from a pool of 128 random patterns; the last 10 letters are random.
    # Expected answers do not use the trie: sets of the inserted words and of all their prefixes.
    n, length = 30_000, 10 + 10

    def to_string(bits, k):  # the first k letters of a 20-bit word, 0 -> 'a', 1 -> 'b'
        return "".join("b" if (bits >> (length - 1 - i)) & 1 else "a" for i in range(k))

    pool = [rand_int(0, 1023) for _ in range(128)]

    def random_word():
        return (pool[rand_int(0, 127)] << 10) | rand_int(0, 1023)

    word_bits = [random_word() for _ in range(n)]
    words = [to_string(w, length) for w in word_bits]
    word_set = set(words)
    prefix_set = {w[:k] for w in word_set for k in range(1, length + 1)}

    queries, want_search, want_prefix = [], [], []
    for k in range(n):
        bits = random_word()
        qlen = length
        if k % 3 == 0:  # an inserted word
            bits = word_bits[rand_int(0, n - 1)]
        elif k % 3 == 1:  # a prefix of one
            bits = word_bits[rand_int(0, n - 1)]
            qlen = rand_int(1, length - 1)
        # else: a fresh random word, present or not
        q = to_string(bits, qlen)
        queries.append(q)
        want_search.append(q in word_set)
        want_prefix.append(q in prefix_set)

    t = Trie()
    got_search, got_prefix = [], []
    with assert_fast(2.0):
        for w in words:
            t.insert(w)
        for q in queries:
            got_search.append(t.search(q))
            got_prefix.append(t.startsWith(q))
    bad_search = sum(1 for g, w in zip(got_search, want_search) if bool(g) != w)
    bad_prefix = sum(1 for g, w in zip(got_prefix, want_prefix) if bool(g) != w)
    assert bad_search == 0, f"{bad_search} search answers were wrong"
    assert bad_prefix == 0, f"{bad_prefix} startsWith answers were wrong"
