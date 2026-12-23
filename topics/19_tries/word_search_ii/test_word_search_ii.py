from word_search_ii import findWords
from dsa_helpers import rand_int, rand_string, assert_fast


def find(board, words):
    # Like the C++ by-value board: the solution gets its own copy to modify.
    return findWords([row[:] for row in board], list(words))


# Obviously-correct reference: one DFS per word.
def brute_dfs(b, used, w, k, r, c):
    if r < 0 or c < 0 or r >= len(b) or c >= len(b[0]):
        return False
    if used[r][c] or b[r][c] != w[k]:
        return False
    if k + 1 == len(w):
        return True
    used[r][c] = True
    ok = (
        brute_dfs(b, used, w, k + 1, r + 1, c)
        or brute_dfs(b, used, w, k + 1, r - 1, c)
        or brute_dfs(b, used, w, k + 1, r, c + 1)
        or brute_dfs(b, used, w, k + 1, r, c - 1)
    )
    used[r][c] = False
    return ok


def brute_find(b, words):
    out = set()
    for w in words:
        used = [[False] * len(b[0]) for _ in b]
        for r in range(len(b)):
            for c in range(len(b[0])):
                if brute_dfs(b, used, w, 0, r, c):
                    out.add(w)
    return sorted(out)


def grid(*rows):
    return [list(r) for r in rows]


def test_examples():
    b1 = grid("oaan", "etae", "ihkr", "iflv")
    assert sorted(find(b1, ["oath", "pea", "eat", "rain"])) == ["eat", "oath"]
    assert find(grid("ab", "cd"), ["abcb"]) == []
    assert sorted(find(grid("a"), ["a", "aa"])) == ["a"]


def test_1x1_board():
    assert sorted(find(grid("a"), ["a"])) == ["a"]
    assert find(grid("a"), ["b"]) == []
    assert find(grid("a"), ["aa", "ab"]) == []


def test_same_word_reachable_two_ways_appears_once():
    # "ab" can start at (0,0) or (1,1) and end at either b.
    assert sorted(find(grid("ab", "ba"), ["ab"])) == ["ab"]


def test_duplicate_entries_in_the_word_list_are_reported_once():
    assert sorted(find(grid("ab"), ["ab", "ab", "ba", "ba", "ab"])) == ["ab", "ba"]


def test_word_needing_a_reused_cell_is_absent():
    assert find(grid("ab"), ["aba"]) == []
    assert find(grid("aa"), ["aaa"]) == []
    assert len(find(grid("ab", "cd"), ["abcb", "abdc", "acdb", "abca"])) == 2


def test_cells_are_reusable_across_different_words():
    assert sorted(find(grid("ab"), ["ab", "ba", "a", "b"])) == ["a", "ab", "b", "ba"]


def test_no_diagonal_moves():
    assert find(grid("ax", "xb"), ["ab"]) == []


def test_word_and_its_own_prefix_are_both_found():
    assert sorted(find(grid("apple"), ["app", "apple", "appl"])) == ["app", "appl", "apple"]


def test_long_word_that_fits_only_along_a_snake_path():
    b = grid("abc", "fed", "ghi")
    assert sorted(find(b, ["abcdefghi", "abcfehgid", "abcdihgfe"])) == ["abcdefghi", "abcdihgfe"]


def test_word_longer_than_the_number_of_cells():
    assert find(grid("ab"), ["abab"]) == []


def test_randomized_vs_brute_force():
    for _ in range(300):
        rows, cols = rand_int(1, 4), rand_int(1, 4)
        b = [[chr(rand_int(ord("a"), ord("b"))) for _ in range(cols)] for _ in range(rows)]
        words = [rand_string(rand_int(1, 6), "a", "b") for _ in range(rand_int(1, 12))]
        assert sorted(find(b, words)) == brute_find(b, words), f"board={b!r} words={words!r}"


def test_large_input():
    # 12x12 board of random letters from {a,b,c}, 3*10^4 random words of length 10 over {a,b,c}.
    # Letters are skewed towards 'a' (85% a, 10% b, 5% c) so that many paths survive several
    # letters; searching the board once per word then repeats a lot of work (several seconds for
    # the per-word DFS), while one shared trie walk does not.
    # Expected answer: enumerate every simple path of length <= 10 on the board once, collecting
    # the strings they spell, then look each distinct word up in that set.
    R = C = 12
    max_len = 10

    def skewed_letter():  # 'a' 85%, 'b' 10%, 'c' 5%
        x = rand_int(0, 19)
        return "a" if x < 17 else ("b" if x < 19 else "c")

    board = [[skewed_letter() for _ in range(C)] for _ in range(R)]
    words = ["".join(skewed_letter() for _ in range(max_len)) for _ in range(30_000)]

    reachable = set()
    used = [[False] * C for _ in range(R)]

    def walk(r, c, spelled):
        if r < 0 or c < 0 or r >= R or c >= C or used[r][c]:
            return
        spelled += board[r][c]
        reachable.add(spelled)
        if len(spelled) == max_len:
            return
        used[r][c] = True
        walk(r + 1, c, spelled)
        walk(r - 1, c, spelled)
        walk(r, c + 1, spelled)
        walk(r, c - 1, spelled)
        used[r][c] = False

    for r in range(R):
        for c in range(C):
            walk(r, c, "")

    want = sorted({w for w in words if w in reachable})
    assert len(want) > 100  # the instance is meaningful: many words are present

    work = [row[:] for row in board]
    with assert_fast(2.0):
        got = findWords(work, words)
    assert sorted(got) == want
