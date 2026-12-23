import pytest

from range_sum_query_2d import NumMatrix
from dsa_helpers import rand_int, rand_list, assert_fast


def brute(m, r1, c1, r2, c2):
    return sum(m[r][c] for r in range(r1, r2 + 1) for c in range(c1, c2 + 1))


EXAMPLE = [[3, 0, 1, 4, 2], [5, 6, 3, 2, 1], [1, 2, 0, 1, 5], [4, 1, 0, 1, 7], [1, 0, 3, 0, 5]]
THREE = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]


def test_examples():
    nm = NumMatrix(EXAMPLE)
    assert nm.sumRegion(2, 1, 4, 3) == 8
    assert nm.sumRegion(1, 1, 2, 2) == 11
    assert nm.sumRegion(1, 2, 2, 4) == 12


@pytest.mark.parametrize(
    "matrix, queries",
    [
        ([[-3]], [((0, 0, 0, 0), -3)]),
        ([[9]], [((0, 0, 0, 0), 9)]),
        ([[1, 2, 3], [4, 5, 6]], [((0, 0, 1, 2), 21)]),
        ([[1, -2, 3, -4]], [((0, 0, 0, 3), -2), ((0, 2, 0, 3), -1)]),
        ([[1], [-2], [3], [-4]], [((0, 0, 3, 0), -2), ((2, 0, 3, 0), -1)]),
        (
            THREE,
            [((1, 1, 1, 1), 5), ((0, 0, 0, 0), 1), ((0, 2, 0, 2), 3), ((2, 0, 2, 0), 7), ((2, 2, 2, 2), 9)],
        ),
        (THREE, [((0, 0, 0, 2), 6), ((0, 0, 2, 0), 12), ((0, 1, 1, 2), 16)]),
        ([[-1, -2], [-3, -4]], [((0, 0, 1, 1), -10), ((1, 0, 1, 1), -7)]),
    ],
    ids=[
        "1x1 matrix",
        "1x1 matrix, positive",
        "whole matrix",
        "single row",
        "single column",
        "single cell in the interior and in each corner",
        "regions on the top and left borders",
        "negative values",
    ],
)
def test_edge_cases(matrix, queries):
    nm = NumMatrix(matrix)
    for (r1, c1, r2, c2), want in queries:
        assert nm.sumRegion(r1, c1, r2, c2) == want, f"sumRegion({r1}, {c1}, {r2}, {c2}) on {matrix}"


def test_randomized():
    for _ in range(300):
        rows, cols = rand_int(1, 8), rand_int(1, 8)
        m = [rand_list(cols, -10_000, 10_000) for _ in range(rows)]
        nm = NumMatrix(m)
        for _ in range(20):
            r1 = rand_int(0, rows - 1)
            r2 = rand_int(r1, rows - 1)
            c1 = rand_int(0, cols - 1)
            c2 = rand_int(c1, cols - 1)
            assert nm.sumRegion(r1, c1, r2, c2) == brute(m, r1, c1, r2, c2), f"m={m} ({r1},{c1})-({r2},{c2})"


def test_large_input():
    # Queries start near the top-left and end near the bottom-right, so a per-query cell scan
    # touches ~3.6*10^4 cells each: ~3.6*10^9 adds in total.
    n = 200
    m = [[(i * 131 + j * 71) % 2001 - 1000 for j in range(n)] for i in range(n)]
    pre = [[0] * (n + 1) for _ in range(n + 1)]  # independent check of the answers
    for i in range(n):
        for j in range(n):
            pre[i + 1][j + 1] = m[i][j] + pre[i][j + 1] + pre[i + 1][j] - pre[i][j]
    queries = [
        (rand_int(0, 20), rand_int(0, 20), rand_int(n - 21, n - 1), rand_int(n - 21, n - 1))
        for _ in range(100_000)
    ]
    with assert_fast(2.0):
        nm = NumMatrix(m)
        got = [nm.sumRegion(r1, c1, r2, c2) for r1, c1, r2, c2 in queries]
        whole = nm.sumRegion(0, 0, n - 1, n - 1)
    want = [pre[r2 + 1][c2 + 1] - pre[r1][c2 + 1] - pre[r2 + 1][c1] + pre[r1][c1] for r1, c1, r2, c2 in queries]
    assert got == want
    assert whole == pre[n][n]
    assert pre[n][n] != 0
