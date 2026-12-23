import pytest

from search_2d_matrix import searchMatrix
from dsa_helpers import rand_int

INT_MIN = -(2**31)
INT_MAX = 2**31 - 1


def test_examples():
    m = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    assert searchMatrix(m, 3) is True
    assert searchMatrix(m, 13) is False
    assert searchMatrix([[4]], 4) is True


def test_1x1():
    assert searchMatrix([[4]], 4) is True
    assert searchMatrix([[4]], 3) is False
    assert searchMatrix([[4]], 5) is False


def test_single_row():
    m = [[1, 3, 5, 7, 9]]
    for x in (1, 3, 5, 7, 9):
        assert searchMatrix(m, x) is True, f"target={x}"
    for x in (0, 2, 4, 6, 8, 10):
        assert searchMatrix(m, x) is False, f"target={x}"


def test_single_column():
    m = [[1], [3], [5], [7], [9]]
    for x in (1, 3, 5, 7, 9):
        assert searchMatrix(m, x) is True, f"target={x}"
    for x in (0, 2, 4, 6, 8, 10):
        assert searchMatrix(m, x) is False, f"target={x}"


def test_target_between_rows():
    m = [[1, 3, 5], [10, 12, 14], [20, 22, 24]]
    assert searchMatrix(m, 6) is False  # after row 0's last
    assert searchMatrix(m, 9) is False  # before row 1's first
    assert searchMatrix(m, 15) is False
    assert searchMatrix(m, 19) is False


def test_first_and_last_cells_and_values_outside_the_range():
    m = [[1, 3, 5], [10, 12, 14], [20, 22, 24]]
    assert searchMatrix(m, 1) is True
    assert searchMatrix(m, 24) is True
    assert searchMatrix(m, 0) is False
    assert searchMatrix(m, 25) is False
    assert searchMatrix(m, INT_MIN) is False
    assert searchMatrix(m, INT_MAX) is False


@pytest.mark.parametrize("x", range(0, 13))
def test_every_row_boundary(x):
    m = [[1, 2], [4, 5], [7, 8], [10, 11]]
    present = x % 3 != 0 and 1 <= x <= 11
    assert searchMatrix(m, x) is present, f"target={x}"


def test_extreme_values():
    m = [[INT_MIN, -5], [0, INT_MAX]]
    assert searchMatrix(m, INT_MIN) is True
    assert searchMatrix(m, INT_MAX) is True
    assert searchMatrix(m, 1) is False


def test_randomized_vs_brute_force():
    for _ in range(300):
        rows, cols = rand_int(1, 8), rand_int(1, 8)
        m = []
        v = rand_int(-20, 0)
        for _ in range(rows):
            row = []
            for _ in range(cols):
                row.append(v)
                v += rand_int(0, 3)  # non-decreasing inside a row
            m.append(row)
            v += 1  # strictly greater than the previous row's last
        target = rand_int(-25, v + 5)
        expected = any(target in row for row in m)
        assert searchMatrix(m, target) is expected, f"matrix={m}, target={target}"
