import pytest

from num_islands import numIslands
from dsa_helpers import rand_int, assert_fast


# Build a grid of one-character strings from rows like "1100".
def make(*rows):
    return [list(r) for r in rows]


# The C++ function takes the grid by value; Python passes a reference, so hand over a copy.
def solve(grid):
    return numIslands([row[:] for row in grid])


# Reference: label propagation until stable (each land cell holds the smallest index in its island).
def brute(g):
    rows, cols = len(g), len(g[0])
    label = [[r * cols + c if g[r][c] == "1" else -1 for c in range(cols)] for r in range(rows)]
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
    return sum(1 for r in range(rows) for c in range(cols) if label[r][c] == r * cols + c)


def check(grid, expected):
    got = solve(grid)
    assert got == expected, f"numIslands returned {got!r}, expected {expected} for {[''.join(r) for r in grid]}"


def test_examples():
    check(make("11110", "11010", "11000", "00000"), 1)
    check(make("11000", "11000", "00100", "00011"), 3)


@pytest.mark.parametrize(
    "grid, expected",
    [
        (make("0000", "0000", "0000"), 0),
        (make("1111", "1111", "1111"), 1),
        (make("1"), 1),
        (make("0"), 0),
        (make("10", "01"), 2),
        (make("100", "010", "001"), 3),
        (make("1101011"), 3),
        (make("111"), 1),
        (make("1", "0", "1", "1", "0"), 2),
        (make("0", "0"), 0),
        (make("11111", "00001", "11101", "10001", "11111"), 1),
        (make("1010", "0101", "1010", "0101"), 8),
    ],
    ids=[
        "all water",
        "all land",
        "1x1 land",
        "1x1 water",
        "diagonal cells are not connected (2x2)",
        "diagonal cells are not connected (3x3)",
        "1xN with gaps",
        "1xN all land",
        "Nx1 with gaps",
        "Nx1 all water",
        "a spiral is one island",
        "checkerboard",
    ],
)
def test_edge_cases(grid, expected):
    check(grid, expected)


def test_randomized_vs_label_propagation():
    for _ in range(300):
        rows, cols = rand_int(1, 8), rand_int(1, 8)
        g = [["1" if rand_int(0, 99) < 45 else "0" for _ in range(cols)] for _ in range(rows)]
        check(g, brute(g))


def test_large_input():
    # 300 x 300, all land: one island. A recursive DFS on this grid goes tens of thousands of calls deep, far past
    # Python's recursion limit; a per-cell flood fill (O((rows*cols)^2)) does not finish in time.
    g = [["1"] * 300 for _ in range(300)]
    with assert_fast(2.0):
        got = numIslands(g)
    assert got == 1
