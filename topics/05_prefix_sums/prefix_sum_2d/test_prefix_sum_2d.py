import pytest

from prefix_sum_2d import PrefixSum2D
from dsa_helpers import rand_int, rand_list, assert_fast

INT_MAX = 2**31 - 1
INT_MIN = -(2**31)


def brute(g, r1, c1, r2, c2):
    return sum(g[r][c] for r in range(r1, r2 + 1) for c in range(c1, c2 + 1))


# Sum of the integers a..b.
def range_total(a, b):
    return (a + b) * (b - a + 1) // 2


EXAMPLE = [[3, 0, 1, 4, 2], [5, 6, 3, 2, 1], [1, 2, 0, 1, 5], [4, 1, 0, 1, 7], [1, 0, 3, 0, 5]]
THREE = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]


def test_examples():
    ps = PrefixSum2D(EXAMPLE)
    assert ps.sumRegion(2, 1, 4, 3) == 8
    assert ps.sumRegion(1, 1, 2, 2) == 11
    assert ps.sumRegion(1, 2, 2, 4) == 12


@pytest.mark.parametrize(
    "grid, queries",
    [
        ([[5]], [((0, 0, 0, 0), 5)]),
        ([[-7]], [((0, 0, 0, 0), -7)]),
        ([[1, 2, 3], [4, 5, 6]], [((0, 0, 1, 2), 21)]),
        ([[1, -2, 3, -4]], [((0, 1, 0, 3), -3)]),
        ([[1], [-2], [3], [-4]], [((1, 0, 3, 0), -3)]),
        (THREE, [((1, 1, 1, 1), 5), ((2, 2, 2, 2), 9), ((0, 2, 0, 2), 3)]),
        (THREE, [((0, 0, 0, 0), 1), ((0, 0, 1, 1), 12), ((0, 1, 2, 1), 15), ((1, 0, 1, 2), 15)]),
        (
            [[INT_MAX, INT_MAX], [INT_MAX, INT_MAX]],
            [((0, 0, 1, 1), 4 * INT_MAX), ((0, 0, 0, 1), 2 * INT_MAX), ((1, 1, 1, 1), INT_MAX)],
        ),
        ([[INT_MIN] * 3, [INT_MIN] * 3], [((0, 0, 1, 2), 6 * INT_MIN)]),
        ([[INT_MAX, INT_MIN], [INT_MIN, INT_MAX]], [((0, 0, 1, 1), -2), ((0, 0, 0, 1), -1)]),
    ],
    ids=[
        "1x1 grid",
        "1x1 grid with a negative value",
        "full-grid query",
        "single row grid",
        "single column grid",
        "single cell inside a larger grid",
        "rectangles touching the top-left border",
        "values near 2^31 - 1, region sums above that",
        "values near -2^31",
        "mixed extremes cancel",
    ],
)
def test_edge_cases(grid, queries):
    ps = PrefixSum2D(grid)
    for (r1, c1, r2, c2), want in queries:
        assert ps.sumRegion(r1, c1, r2, c2) == want, f"sumRegion({r1}, {c1}, {r2}, {c2}) on {grid}"


def test_randomized():
    for _ in range(300):
        rows, cols = rand_int(1, 8), rand_int(1, 8)
        g = [rand_list(cols, -100, 100) for _ in range(rows)]
        ps = PrefixSum2D(g)
        for _ in range(20):
            r1 = rand_int(0, rows - 1)
            r2 = rand_int(r1, rows - 1)
            c1 = rand_int(0, cols - 1)
            c2 = rand_int(c1, cols - 1)
            assert ps.sumRegion(r1, c1, r2, c2) == brute(g, r1, c1, r2, c2), f"g={g} ({r1},{c1})-({r2},{c2})"


def test_randomized_huge_values():
    for _ in range(100):
        rows, cols = rand_int(1, 6), rand_int(1, 6)
        g = [rand_list(cols, INT_MAX - 1000, INT_MAX) for _ in range(rows)]
        ps = PrefixSum2D(g)
        r1 = rand_int(0, rows - 1)
        r2 = rand_int(r1, rows - 1)
        c1 = rand_int(0, cols - 1)
        c2 = rand_int(c1, cols - 1)
        assert ps.sumRegion(r1, c1, r2, c2) == brute(g, r1, c1, r2, c2), f"g={g} ({r1},{c1})-({r2},{c2})"


def test_large_input():
    # grid[i][j] = K + i + j, so any rectangle sum has a closed form and totals reach ~10^12.
    # Queries are random, averaging ~10^5 cells each, so a per-query cell scan does ~10^10 adds.
    n = 1000
    K = 2_000_000
    g = [[K + i + j for j in range(n)] for i in range(n)]
    queries = []
    want = []
    for _ in range(100_000):
        r1 = rand_int(0, n - 1)
        r2 = rand_int(r1, n - 1)
        c1 = rand_int(0, n - 1)
        c2 = rand_int(c1, n - 1)
        h, w = r2 - r1 + 1, c2 - c1 + 1
        queries.append((r1, c1, r2, c2))
        want.append(h * w * K + w * range_total(r1, r2) + h * range_total(c1, c2))
    with assert_fast(2.0):
        ps = PrefixSum2D(g)
        got = [ps.sumRegion(r1, c1, r2, c2) for r1, c1, r2, c2 in queries]
    assert got == want
    assert max(want) > INT_MAX
