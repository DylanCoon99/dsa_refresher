import pytest

from n_queens import solveNQueens


def outer_sorted(boards):
    return sorted(boards)


def has_duplicates(boards):
    return len({tuple(b) for b in boards}) != len(boards)


# One queen per row, per column, per "/" diagonal and per "\" diagonal; only 'Q' and '.' characters.
def valid_board(b, n):
    if len(b) != n:
        return False
    cols, d1, d2 = set(), set(), set()
    for r in range(n):
        if len(b[r]) != n:
            return False
        queens = 0
        for c in range(n):
            if b[r][c] not in "Q.":
                return False
            if b[r][c] == "Q":
                queens += 1
                if c in cols or (r + c) in d1 or (r - c) in d2:
                    return False
                cols.add(c)
                d1.add(r + c)
                d2.add(r - c)
        if queens != 1:
            return False
    return True


def test_examples():
    assert outer_sorted(solveNQueens(4)) == [["..Q.", "Q...", "...Q", ".Q.."], [".Q..", "...Q", "Q...", "..Q."]]
    assert solveNQueens(1) == [["Q"]]
    assert solveNQueens(3) == []


def test_n_equals_one():
    assert solveNQueens(1) == [["Q"]]


def test_n_two_and_three_have_no_placement():
    assert solveNQueens(2) == []
    assert solveNQueens(3) == []


@pytest.mark.parametrize("n,expected", list(enumerate([1, 0, 0, 2, 10, 4, 40, 92, 352], start=1)))
def test_solution_counts_validity_and_no_duplicates(n, expected):
    got = solveNQueens(n)
    assert len(got) == expected, f"n={n}: expected {expected} placements, got {len(got)}"
    assert not has_duplicates(got), f"n={n}: duplicate placement"
    assert all(valid_board(b, n) for b in got), f"n={n}: an invalid board was returned"
