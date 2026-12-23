import pytest

from max_area_island import maxAreaOfIsland
from dsa_helpers import rand_int


# The C++ function takes the grid by value; Python passes a reference, so hand over a copy.
def solve(grid):
    return maxAreaOfIsland([row[:] for row in grid])


# Reference: label propagation until stable, then count cells per label.
def brute(g):
    rows, cols = len(g), len(g[0])
    label = [[r * cols + c if g[r][c] == 1 else -1 for c in range(cols)] for r in range(rows)]
    changed = True
    while changed:
        changed = False
        for r in range(rows):
            for c in range(cols):
                if label[r][c] < 0:
                    continue
                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if not (0 <= nr < rows and 0 <= nc < cols) or label[nr][nc] < 0:
                        continue
                    if label[nr][nc] < label[r][c]:
                        label[r][c] = label[nr][nc]
                        changed = True
    count = {}
    best = 0
    for row in label:
        for lab in row:
            if lab >= 0:
                count[lab] = count.get(lab, 0) + 1
                best = max(best, count[lab])
    return best


def check(grid, expected):
    got = solve(grid)
    assert got == expected, f"maxAreaOfIsland({grid}) returned {got!r}, expected {expected}"


def test_examples():
    check([[0, 1, 1, 0], [0, 1, 0, 0], [1, 0, 0, 1]], 3)
    check([[1, 1, 0, 1, 1], [1, 0, 0, 0, 1], [0, 0, 0, 0, 0], [1, 1, 1, 1, 0]], 4)
    check([[0, 0, 0], [0, 0, 0]], 0)


@pytest.mark.parametrize(
    "grid, expected",
    [
        ([[0] * 3 for _ in range(3)], 0),
        ([[1]], 1),
        ([[0]], 0),
        ([[0, 0, 0], [0, 1, 0], [0, 0, 0]], 1),
        ([[1, 1, 0, 1, 1], [0, 0, 0, 0, 0]], 2),
        ([[1] * 5 for _ in range(4)], 20),
        ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], 1),
        ([[1, 1, 0, 1, 1, 1]], 3),
        ([[1], [1], [1], [0], [1]], 3),
        ([[1, 1, 1, 1], [0, 0, 0, 1], [1, 1, 0, 1], [0, 0, 0, 1], [1, 1, 1, 1], [0, 0, 0, 0], [1, 1, 0, 0]], 11),
    ],
    ids=[
        "no land",
        "a single land cell",
        "a single water cell",
        "one land cell among water",
        "two islands of equal size",
        "all land",
        "diagonal cells are not connected",
        "1xN",
        "Nx1",
        "a winding island larger than the straight ones",
    ],
)
def test_edge_cases(grid, expected):
    check(grid, expected)


def test_randomized_vs_label_propagation():
    for _ in range(300):
        rows, cols = rand_int(1, 8), rand_int(1, 8)
        g = [[1 if rand_int(0, 99) < 50 else 0 for _ in range(cols)] for _ in range(rows)]
        check(g, brute(g))
