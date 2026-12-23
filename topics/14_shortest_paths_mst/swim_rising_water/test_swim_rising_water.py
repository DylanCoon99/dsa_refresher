import pytest

from dsa_helpers import assert_fast, rand_int, rng
from swim_rising_water import swimInWater


def random_permutation_grid(n):
    v = list(range(n * n))
    rng().shuffle(v)
    return [v[r * n:(r + 1) * n] for r in range(n)]


# Brute force: DFS over every simple route, tracking the highest cell; keep the smallest.
def brute(g):
    n = len(g)
    seen = [[False] * n for _ in range(n)]
    seen[0][0] = True
    best = [10**9]

    def dfs(r, c, worst):
        if r == n - 1 and c == n - 1:
            best[0] = min(best[0], worst)
            return
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if nr < 0 or nc < 0 or nr >= n or nc >= n or seen[nr][nc]:
                continue
            seen[nr][nc] = True
            dfs(nr, nc, max(worst, g[nr][nc]))
            seen[nr][nc] = False

    dfs(0, 0, g[0][0])
    return best[0]


def check(grid, expected):
    got = swimInWater(grid)
    assert got == expected, f"swimInWater({grid}) returned {got!r}, expected {expected}"


def test_examples():
    check([[0, 2], [1, 3]], 3)
    check([[0, 1, 2, 3, 4], [24, 23, 22, 21, 5], [12, 13, 14, 15, 16], [11, 17, 18, 19, 20], [10, 9, 8, 7, 6]], 16)
    check([[0]], 0)


def test_single_cell():
    check([[0]], 0)


@pytest.mark.parametrize(
    "grid, expected",
    [
        ([[0, 1], [2, 3]], 3),
        ([[0, 3], [1, 2]], 2),
        ([[1, 0], [3, 2]], 2),
        ([[2, 1], [3, 0]], 2),  # the end cell is low but the start is 2
    ],
    ids=["ascending", "end is not the highest", "start is 1", "start is 2, end is 0"],
)
def test_2x2_grids(grid, expected):
    check(grid, expected)


@pytest.mark.parametrize(
    "grid, expected",
    [
        ([[3, 0], [1, 2]], 3),
        ([[8, 0, 1], [2, 3, 4], [5, 6, 7]], 8),
    ],
    ids=["2x2", "3x3"],
)
def test_the_start_is_the_highest_cell(grid, expected):
    check(grid, expected)


def test_the_end_is_the_highest_cell():
    check([[0, 1, 2], [3, 4, 5], [6, 7, 8]], 8)


@pytest.mark.parametrize(
    "grid, expected",
    [
        # The direct way down the middle passes 8; the route around the edge peaks at 4.
        ([[0, 1, 2], [8, 7, 3], [6, 5, 4]], 4),
        ([[0, 8, 5], [1, 7, 4], [2, 3, 6]], 6),
    ],
    ids=["around the edge", "down the left column"],
)
def test_a_detour_beats_a_high_direct_route(grid, expected):
    check(grid, expected)


def test_randomized_vs_path_enumeration():
    for _ in range(200):
        g = random_permutation_grid(rand_int(1, 5))
        check(g, brute(g))


def test_large_input():
    # 50 x 50 serpentine corridor: rows 0, 2, ..., 48 joined by one connector cell in each odd row, then the
    # last cell (49, 49) below the end of row 48. Corridor cells get 0, 1, 2, ... in path order (L = 1275
    # cells); every other cell gets a shuffled value from L .. 2499. The route along the corridor peaks at
    # L - 1 = 1274, and any route that leaves the corridor must cross a cell with value >= L, so the answer is 1274.
    n = 50
    g = [[-1] * n for _ in range(n)]
    nxt = 0
    for r in range(0, n, 2):
        left_to_right = (r // 2) % 2 == 0
        for i in range(n):
            g[r][i if left_to_right else n - 1 - i] = nxt
            nxt += 1
        if r + 1 < n:
            g[r + 1][n - 1 if left_to_right else 0] = nxt
            nxt += 1
    corridor = nxt
    assert corridor == 1275
    walls = list(range(corridor, n * n))
    rng().shuffle(walls)
    w = 0
    for row in g:
        for c in range(n):
            if row[c] == -1:
                row[c] = walls[w]
                w += 1
    assert w == len(walls)
    assert g[0][0] == 0
    with assert_fast(2.0):
        got = swimInWater(g)
    assert got == corridor - 1, f"swimInWater on the 50 x 50 corridor grid returned {got!r}, expected {corridor - 1}"
