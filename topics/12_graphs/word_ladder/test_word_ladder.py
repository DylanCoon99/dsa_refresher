from collections import deque
from itertools import product

import pytest

from word_ladder import ladderLength
from dsa_helpers import rand_int, rand_string, rng, assert_fast


def one_apart(a, b):
    return sum(x != y for x, y in zip(a, b)) == 1


# Brute force: BFS comparing each word with the whole list.
def brute(begin, end, words):
    if end not in words:
        return 0
    seen = {begin}
    queue = deque([(begin, 1)])
    while queue:
        w, length = queue.popleft()
        if w == end:
            return length
        for nb in words:
            if one_apart(w, nb) and nb not in seen:
                seen.add(nb)
                queue.append((nb, length + 1))
    return 0


def check(begin, end, words, expected):
    got = ladderLength(begin, end, words)
    assert got == expected, f"ladderLength({begin!r}, {end!r}, {words}) returned {got!r}, expected {expected}"


def test_examples():
    check("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"], 5)
    check("hit", "cog", ["hot", "dot", "dog", "lot", "log"], 0)
    check("a", "c", ["a", "b", "c"], 2)


@pytest.mark.parametrize(
    "begin, end, words, expected",
    [
        ("hit", "hot", ["dot", "dog"], 0),
        ("aa", "bb", ["ab", "ba"], 0),
        ("hit", "hot", ["hot"], 2),
        ("abc", "abd", ["abd", "xyz"], 2),
        ("aaa", "zzz", ["aab", "abb", "zzz", "zzy"], 0),
        ("hit", "cog", ["cog", "cot"], 0),
        ("hit", "hot", ["hot", "hat"], 2),
        ("hit", "hot", ["hit", "hot"], 2),
        # Every route from aaa to bbb needs 3 changes (4 words); the x-words are a dead-end detour.
        ("aaa", "bbb", ["aab", "abb", "bbb", "aba", "baa", "bba", "xaa", "xxa", "xxx", "bxx"], 4),
        ("a", "c", ["c"], 2),
        # Each word in the list differs from the next by one letter; no shortcut exists.
        ("aaaa", "bbbb", ["baaa", "bbaa", "bbba", "bbbb"], 5),
    ],
    ids=[
        "endWord not in the list (one step away)",
        "endWord not in the list (two letters)",
        "a single step",
        "a single step with an unrelated word",
        "no path (disconnected end)",
        "no path (end unreachable)",
        "beginWord is not in the list",
        "beginWord is in the list",
        "several routes, the shortest counts",
        "single-letter words",
        "a long forced chain",
    ],
)
def test_edge_cases(begin, end, words, expected):
    check(begin, end, words, expected)


def test_randomized_vs_all_pairs_brute_force():
    for _ in range(300):
        length, n = rand_int(1, 3), rand_int(1, 12)
        words = sorted({rand_string(length, "a", "c") for _ in range(n)})
        begin = rand_string(length, "a", "c")
        end = rand_string(length, "a", "c")
        while end == begin:
            end = rand_string(length, "a", "c")
        check(begin, end, words, brute(begin, end, words))


def test_large_input():
    # 5000 distinct words of length 5: every word whose letters at positions 0-3 come from
    # {a..e} and whose last letter comes from {a..h} (5*5*5*5*8 = 5000). In this set two words are
    # neighbors exactly when they differ in one position, so the ladder length from "zaaaa" (not in
    # the list) to "eeeeh" is 1 + the number of positions that differ: all 5, giving 6. An
    # all-pairs neighbor search (O(n^2 * L)) does not finish in time.
    words = ["".join(p) for p in product("abcde", "abcde", "abcde", "abcde", "abcdefgh")]
    assert len(words) == 5000
    rng().shuffle(words)
    with assert_fast(2.0):
        got = ladderLength("zaaaa", "eeeeh", words)
    assert got == 6
