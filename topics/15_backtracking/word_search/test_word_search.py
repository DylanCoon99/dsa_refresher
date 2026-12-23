from word_search import exist
from dsa_helpers import rand_int, rand_string


# Fresh board of single-character cells on every call, so a solution that edits its board
# cannot affect another check.
def B(*rows):
    return [list(r) for r in rows]


CLASSIC = ("ABCE", "SFCS", "ADEE")


# Brute force: track every reachable (cell, visited-mask) state after matching each prefix.
# Boards are small (at most 3x3), so the visited set fits in a bitmask.
def brute(b, w):
    R, C = len(b), len(b[0])
    states = {(r * C + c, 1 << (r * C + c)) for r in range(R) for c in range(C) if b[r][c] == w[0]}
    for i in range(1, len(w)):
        if not states:
            break
        nxt = set()
        for cell, mask in states:
            r, c = divmod(cell, C)
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                if not (0 <= nr < R and 0 <= nc < C):
                    continue
                idx = nr * C + nc
                if mask >> idx & 1 or b[nr][nc] != w[i]:
                    continue
                nxt.add((idx, mask | 1 << idx))
        states = nxt
    return bool(states)


def test_examples():
    assert exist(B(*CLASSIC), "ABCCED")
    assert exist(B(*CLASSIC), "SEE")
    assert not exist(B(*CLASSIC), "ABCB")


def test_single_cell_matching():
    assert exist(B("A"), "A")


def test_single_cell_not_matching():
    assert not exist(B("A"), "B")


def test_word_longer_than_the_number_of_cells():
    assert not exist(B("AA"), "AAA")
    assert not exist(B("AA", "AA"), "AAAAA")


def test_a_cell_may_not_be_reused():
    assert not exist(B("AB"), "ABA")
    assert exist(B("AB"), "AB")
    assert exist(B("AB"), "BA")


def test_word_uses_every_cell_of_a_1_by_n_board():
    assert exist(B("ABCD"), "DCBA")


def test_snake_path_through_every_cell():
    snake = ("ABCD", "HGFE", "IJKL")
    assert exist(B(*snake), "ABCDEFGHIJKL")
    assert not exist(B(*snake), "ABCDEFGHIJKM")
    assert not exist(B(*snake), "ABCDGHIJKL")  # D and G are not adjacent


def test_diagonal_moves_are_not_allowed():
    assert not exist(B("AX", "XB"), "AB")


def test_dead_end_branch_must_be_abandoned():
    # Starting at the left A and going right dead-ends; the answer is the path from the right A.
    assert exist(B("AAB"), "AAB")
    assert not exist(B("AAB"), "ABA")


def test_all_same_letter_exact_cell_count():
    assert exist(B("AAA", "AAA", "AAA"), "A" * 9)
    assert not exist(B("AAA", "AAA", "AAA"), "A" * 10)


def test_randomized_vs_brute_force():
    for _ in range(400):
        R, C = rand_int(1, 3), rand_int(1, 3)
        rows = [rand_string(C, "A", "C") for _ in range(R)]
        w = rand_string(rand_int(1, 6), "A", "C")
        assert exist(B(*rows), w) == brute(B(*rows), w), f"board={rows}, word={w!r}"
