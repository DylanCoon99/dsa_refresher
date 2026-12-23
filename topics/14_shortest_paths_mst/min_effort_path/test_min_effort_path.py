import pytest

from dsa_helpers import assert_fast, rand_int
from min_effort_path import minimumEffortPath


# Brute force: DFS over every simple route, tracking the largest step; keep the best.
def brute(g):
    rows, cols = len(g), len(g[0])
    seen = [[False] * cols for _ in range(rows)]
    seen[0][0] = True
    best = [10**9]

    def dfs(r, c, worst):
        if r == rows - 1 and c == cols - 1:
            best[0] = min(best[0], worst)
            return
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if nr < 0 or nc < 0 or nr >= rows or nc >= cols or seen[nr][nc]:
                continue
            seen[nr][nc] = True
            dfs(nr, nc, max(worst, abs(g[nr][nc] - g[r][c])))
            seen[nr][nc] = False

    dfs(0, 0, 0)
    return best[0]


# Independent reference for the large random grid: binary search on the allowed step, flood fill to check.
def binary_search_flood_fill(g):
    rows, cols = len(g), len(g[0])

    def reachable(limit):
        seen = [[False] * cols for _ in range(rows)]
        stack = [(0, 0)]
        seen[0][0] = True
        while stack:
            r, c = stack.pop()
            if r == rows - 1 and c == cols - 1:
                return True
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if nr < 0 or nc < 0 or nr >= rows or nc >= cols or seen[nr][nc]:
                    continue
                if abs(g[nr][nc] - g[r][c]) > limit:
                    continue
                seen[nr][nc] = True
                stack.append((nr, nc))
        return False

    lo, hi = 0, 1_000_000
    while lo < hi:
        mid = (lo + hi) // 2
        if reachable(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def check(grid, expected):
    got = minimumEffortPath(grid)
    assert got == expected, f"minimumEffortPath({grid}) returned {got!r}, expected {expected}"


def test_examples():
    check([[1, 2, 2], [3, 8, 2], [5, 3, 5]], 2)
    check([[1, 2, 3], [3, 8, 4], [5, 3, 5]], 1)
    check([[7]], 0)


@pytest.mark.parametrize("grid", [[[1]], [[1_000_000]]], ids=["minimum height", "maximum height"])
def test_single_cell(grid):
    check(grid, 0)


@pytest.mark.parametrize(
    "grid, expected",
    [
        ([[1, 5, 2, 9]], 7),
        ([[1], [5], [2]], 4),
        ([[4, 4, 4, 4, 4]], 0),
        ([[3, 1]], 2),
    ],
    ids=["row with ups and downs", "column", "flat row", "two cells"],
)
def test_single_row_and_single_column(grid, expected):
    check(grid, expected)


@pytest.mark.parametrize(
    "grid",
    [
        [[5, 5, 5], [5, 5, 5], [5, 5, 5]],
        # Equal heights along a detour: the corridor of 7s costs 0 even though it is longer.
        [[7, 7, 7], [1, 1, 7], [9, 9, 7]],
    ],
    ids=["flat grid", "equal-height detour"],
)
def test_equal_heights(grid):
    check(grid, 0)


@pytest.mark.parametrize(
    "grid",
    [
        # The direct way down the middle jumps from 1 to 10; going around keeps every step at 1.
        [[1, 2, 3], [9, 10, 4], [8, 9, 5]],
        # Going straight costs 9 on the first step; the detour along the top costs 1.
        [[1, 2], [10, 3]],
    ],
    ids=["around the jump", "along the top"],
)
def test_a_longer_route_has_the_smaller_effort(grid):
    check(grid, 1)


@pytest.mark.parametrize(
    "grid",
    [[[1, 1_000_000]], [[1_000_000, 1], [1, 1_000_000]]],
    ids=["one huge step", "two huge steps"],
)
def test_heights_at_the_extremes(grid):
    check(grid, 999_999)


def test_randomized_vs_path_enumeration():
    for _ in range(200):
        rows, cols = rand_int(1, 4), rand_int(1, 4)
        hi = 1_000_000 if rand_int(1, 4) == 1 else 10
        g = [[rand_int(1, hi) for _ in range(cols)] for _ in range(rows)]
        check(g, brute(g))


def test_large_serpentine_corridor():
    # 100 x 100 serpentine corridor. Corridor cells hold 1, 2, 3, ... in path order (rows 0, 2, ..., 98
    # joined by one connector cell in each odd row, then all of row 99); every other cell is 10^6.
    # Any step between two corridor cells that are not consecutive on the path differs by at least 2, and
    # any step from the corridor into a wall differs by about 10^6, so only the path itself has effort 1.
    n = 100
    g = [[1_000_000] * n for _ in range(n)]
    nxt = 1
    for r in range(0, n - 1, 2):
        left_to_right = (r // 2) % 2 == 0
        for i in range(n):
            g[r][i if left_to_right else n - 1 - i] = nxt
            nxt += 1
        if r + 2 < n - 1:
            g[r + 1][n - 1 if left_to_right else 0] = nxt
            nxt += 1
    # Row 98 runs right to left and ends at column 0; row 99 continues from there.
    g[99][0] = nxt
    nxt += 1
    for c in range(1, n):
        g[99][c] = nxt
        nxt += 1
    with assert_fast(2.0):
        got = minimumEffortPath(g)
    assert got == 1, f"minimumEffortPath on the serpentine corridor returned {got!r}, expected 1"


def test_large_random_grid():
    # A random 100 x 100 grid, checked against binary search + flood fill.
    n = 100
    h = [[rand_int(1, 1_000_000) for _ in range(n)] for _ in range(n)]
    expected = binary_search_flood_fill(h)
    assert expected > 0
    with assert_fast(2.0):
        got = minimumEffortPath(h)
    assert got == expected, f"minimumEffortPath on the random 100 x 100 grid returned {got!r}, expected {expected}"
