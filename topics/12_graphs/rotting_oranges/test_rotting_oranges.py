import pytest

from rotting_oranges import orangesRotting
from dsa_helpers import rand_int, assert_fast


# The C++ function takes the grid by value; Python passes a reference, so hand over a copy.
def solve(grid):
    return orangesRotting([row[:] for row in grid])


def check(grid, expected):
    got = solve(grid)
    assert got == expected, f"orangesRotting({grid}) returned {got!r}, expected {expected}"


# Reference: simulate minute by minute on a copy.
def simulate(grid):
    g = [row[:] for row in grid]
    rows, cols = len(g), len(g[0])
    minutes = 0
    while True:
        nxt = [row[:] for row in g]
        changed = False
        for r in range(rows):
            for c in range(cols):
                if g[r][c] != 1:
                    continue
                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if 0 <= nr < rows and 0 <= nc < cols and g[nr][nc] == 2:
                        nxt[r][c] = 2
                        changed = True
                        break
        if not changed:
            break
        g = nxt
        minutes += 1
    return -1 if any(v == 1 for row in g for v in row) else minutes


def test_examples():
    check([[2, 1, 1], [1, 1, 0], [0, 1, 1]], 4)
    check([[2, 1, 1], [0, 1, 1], [1, 0, 1]], -1)
    check([[0, 2]], 0)


@pytest.mark.parametrize(
    "grid, expected",
    [
        ([[0]], 0),
        ([[2, 2], [0, 2]], 0),
        ([[2, 0, 1]], -1),
        ([[2, 1, 0, 1]], -1),
        ([[1]], -1),
        ([[1, 1], [0, 1]], -1),
        ([[2, 1]], 1),
        # Rotten at both ends of a row of fresh: the middle rots after 4 minutes, not 7.
        ([[2, 1, 1, 1, 1, 1, 1, 1, 2]], 4),
        ([[2, 1, 1, 1, 1, 1, 2]], 3),
        ([[2, 1, 1], [1, 1, 1], [1, 1, 2]], 2),
        ([[1], [1], [2], [1], [1], [1]], 3),
    ],
    ids=[
        "no fresh oranges, a single empty cell",
        "no fresh oranges, rotten and empty cells",
        "unreachable fresh orange",
        "walled-off fresh orange while others rot",
        "no rotten orange, one fresh",
        "no rotten orange, several fresh",
        "single fresh next to single rotten",
        "multi-source spread is simultaneous (9 cells)",
        "multi-source spread is simultaneous (7 cells)",
        "rotten oranges in opposite corners",
        "single column",
    ],
)
def test_edge_cases(grid, expected):
    check(grid, expected)


def test_randomized_vs_minute_by_minute_simulation():
    for _ in range(300):
        rows, cols = rand_int(1, 6), rand_int(1, 6)
        g = []
        for _ in range(rows):
            row = []
            for _ in range(cols):
                x = rand_int(0, 99)
                row.append(0 if x < 20 else (1 if x < 85 else 2))
            g.append(row)
        check(g, simulate(g))


def test_large_input():
    # 300 x 300 of fresh oranges with a rotten one in each corner. A fresh cell (r, c) rots after
    # min(r, 299-r) + min(c, 299-c) minutes (distance to the nearest corner), so the answer is the
    # largest such value: 149 + 149 = 298. A per-orange BFS is O((rows*cols)^2) and does not finish in time.
    n = 300
    g = [[1] * n for _ in range(n)]
    g[0][0] = g[0][n - 1] = g[n - 1][0] = g[n - 1][n - 1] = 2
    with assert_fast(2.0):
        got = orangesRotting(g)
    assert got == 298
