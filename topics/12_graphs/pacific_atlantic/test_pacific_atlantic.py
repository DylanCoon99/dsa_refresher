from collections import deque

import pytest

from pacific_atlantic import pacificAtlantic
from dsa_helpers import rand_int, assert_fast


def normalize(cells):
    return sorted([r, c] for r, c in cells)


def check(heights, expected):
    got = normalize(pacificAtlantic(heights))
    assert got == normalize(expected), f"got {got!r}, expected {normalize(expected)!r}"


# Brute force: from every cell, search downhill and note which borders are touched.
def brute(h):
    rows, cols = len(h), len(h[0])
    out = []
    for sr in range(rows):
        for sc in range(cols):
            seen = {(sr, sc)}
            queue = deque([(sr, sc)])
            pac = atl = False
            while queue:
                r, c = queue.popleft()
                if r == 0 or c == 0:
                    pac = True
                if r == rows - 1 or c == cols - 1:
                    atl = True
                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in seen and h[nr][nc] <= h[r][c]:
                        seen.add((nr, nc))
                        queue.append((nr, nc))
            if pac and atl:
                out.append([sr, sc])
    return out


def test_examples():
    check(
        [[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]],
        [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]],
    )
    check([[1]], [[0, 0]])
    check([[1, 1], [1, 1]], [[0, 0], [0, 1], [1, 0], [1, 1]])


def test_1x1():
    check([[7]], [[0, 0]])


def test_flat_grid_every_cell_reaches_both_oceans():
    check([[5] * 4 for _ in range(3)], [[r, c] for r in range(3) for c in range(4)])


def test_single_row_every_cell_touches_both_the_top_and_the_bottom():
    check([[3, 1, 4, 1, 5]], [[0, c] for c in range(5)])


def test_single_column():
    check([[2], [7], [1]], [[0, 0], [1, 0], [2, 0]])


def test_a_high_peak_in_the_middle_drains_to_both_oceans():
    g = [[1, 1, 1], [1, 9, 1], [1, 1, 1]]
    check(g, brute(g))
    assert [1, 1] in normalize(pacificAtlantic(g))


def test_a_pit_in_the_middle_is_not_in_the_answer():
    g = [[5, 5, 5], [5, 0, 5], [5, 5, 5]]
    got = normalize(pacificAtlantic(g))
    assert [1, 1] not in got, "the pit at (1, 1) cannot drain to either ocean"
    assert got == normalize(brute(g))


def test_strictly_increasing_toward_the_bottom_right():
    check([[1, 2, 3], [2, 3, 4], [3, 4, 5]], [[0, 2], [1, 2], [2, 0], [2, 1], [2, 2]])


def test_randomized_vs_per_cell_search():
    for _ in range(200):
        rows, cols = rand_int(1, 6), rand_int(1, 6)
        g = [[rand_int(0, 4) for _ in range(cols)] for _ in range(rows)]
        check(g, brute(g))


def test_large_input():
    # 300 x 300 with height r + c. Water can only flow toward smaller r + c, so every cell reaches
    # the top/left (Pacific), but only cells already on the bottom row or right column touch the
    # Atlantic. The answer is exactly those 299 + 300 = 599 cells. A per-cell search is
    # O((rows*cols)^2) and does not finish in time.
    n = 300
    g = [[r + c for c in range(n)] for r in range(n)]
    expected = [[r, c] for r in range(n) for c in range(n) if r == n - 1 or c == n - 1]
    with assert_fast(2.0):
        got = pacificAtlantic(g)
    assert normalize(got) == expected
