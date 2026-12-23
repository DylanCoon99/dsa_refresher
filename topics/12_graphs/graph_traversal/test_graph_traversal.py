import pytest

from graph_traversal import bfsOrder, dfsOrder, gridDistances, countRegions
from dsa_helpers import rand_int, assert_fast


# Test-side references: BFS using the order list itself as the queue, and plain recursive DFS
# (the random graphs here are small, so recursion depth is not a concern).
def ref_bfs(g, s):
    seen = [False] * len(g)
    order = [s]
    seen[s] = True
    for v in order:  # the list grows while we iterate: a simple queue
        for w in g[v]:
            if not seen[w]:
                seen[w] = True
                order.append(w)
    return order


def ref_dfs(g, s):
    seen = [False] * len(g)
    order = []

    def visit(v):
        seen[v] = True
        order.append(v)
        for w in g[v]:
            if not seen[w]:
                visit(w)

    visit(s)
    return order


def check_both(g, s, bfs, dfs):
    assert bfsOrder(g, s) == bfs, f"bfsOrder from {s}"
    assert dfsOrder(g, s) == dfs, f"dfsOrder from {s}"


def test_examples():
    # 0 -> 1, 2;  1 -> 3;  2 -> 3;  3 -> (none)
    check_both([[1, 2], [3], [3], []], 0, [0, 1, 2, 3], [0, 1, 3, 2])
    # A branching tree: BFS goes level by level, DFS goes deep first.
    check_both([[1, 2], [3, 4], [5], [], [], []], 0, [0, 1, 2, 3, 4, 5], [0, 1, 3, 4, 2, 5])
    grid = ["..#", "...", "#.."]
    assert gridDistances(grid, 0, 0) == [[0, 1, -1], [1, 2, 3], [-1, 3, 4]]
    assert countRegions(["..#", "#.#", "..#"]) == 1
    assert countRegions([".#.", "###", ".#."]) == 4


@pytest.mark.parametrize(
    "g, s, bfs, dfs",
    [
        ([[1], [0], [3], [2], []], 0, [0, 1], [0, 1]),
        ([[1], [0], [3], [2], []], 2, [2, 3], [2, 3]),
        ([[0, 1], [1, 2], []], 0, [0, 1, 2], [0, 1, 2]),
        ([[], [2], [1]], 0, [0], [0]),
        ([[]], 0, [0], [0]),
        ([[1], [2], [0]], 1, [1, 2, 0], [1, 2, 0]),
        ([[2, 1], [3], [3], [0]], 0, [0, 2, 1, 3], [0, 2, 3, 1]),
        ([[1, 1, 2], [2, 2], []], 0, [0, 1, 2], [0, 1, 2]),
    ],
    ids=[
        "disconnected graph lists only reachable vertices (start 0)",
        "disconnected graph lists only reachable vertices (start 2)",
        "self-loop",
        "start is isolated",
        "single vertex",
        "cycle",
        "diamond with a back edge",
        "repeated (parallel) edges",
    ],
)
def test_graph_edge_cases(g, s, bfs, dfs):
    check_both(g, s, bfs, dfs)


def test_grid_1x1_open():
    assert gridDistances(["."], 0, 0) == [[0]]
    assert countRegions(["."]) == 1


def test_grid_1x1_wall():
    assert countRegions(["#"]) == 0


def test_grid_start_surrounded_by_walls():
    assert gridDistances(["###", "#.#", "###"], 1, 1) == [[-1, -1, -1], [-1, 0, -1], [-1, -1, -1]]
    assert countRegions(["#.#", ".#.", "#.#"]) == 4


def test_grid_unreachable_open_cells_are_minus_one():
    assert gridDistances([".#.", ".#.", ".#."], 0, 0) == [[0, -1, -1], [1, -1, -1], [2, -1, -1]]


def test_grid_path_must_go_around_walls():
    assert gridDistances(["...", ".#.", "..."], 0, 0) == [[0, 1, 2], [1, -1, 3], [2, 3, 4]]


def test_grid_diagonal_cells_are_not_connected():
    assert countRegions([".#", "#."]) == 2
    assert gridDistances([".#", "#."], 0, 0) == [[0, -1], [-1, -1]]


def test_grid_single_row_and_single_column():
    assert gridDistances(["..#.."], 0, 1) == [[1, 0, -1, -1, -1]]
    assert gridDistances([".", ".", "#", "."], 1, 0) == [[1], [0], [-1], [-1]]
    assert countRegions(["..#.."]) == 2


def test_randomized_graphs_vs_reference_bfs_dfs():
    for _ in range(200):
        n, m = rand_int(1, 12), rand_int(0, 25)
        g = [[] for _ in range(n)]
        for _ in range(m):
            u, v = rand_int(0, n - 1), rand_int(0, n - 1)  # may be self-loops or repeats
            g[u].append(v)
            if rand_int(0, 1):
                g[v].append(u)
        s = rand_int(0, n - 1)
        assert bfsOrder(g, s) == ref_bfs(g, s), f"bfsOrder from {s} on {g}"
        assert dfsOrder(g, s) == ref_dfs(g, s), f"dfsOrder from {s} on {g}"


def test_randomized_grids_vs_relaxation_reference():
    steps = ((1, 0), (-1, 0), (0, 1), (0, -1))
    for _ in range(100):
        rows, cols = rand_int(1, 7), rand_int(1, 7)
        cells = [["#" if rand_int(0, 99) < 30 else "." for _ in range(cols)] for _ in range(rows)]
        sr, sc = rand_int(0, rows - 1), rand_int(0, cols - 1)
        cells[sr][sc] = "."
        grid = ["".join(row) for row in cells]
        # Reference: Bellman-Ford style relaxation until nothing changes.
        want = [[-1] * cols for _ in range(rows)]
        want[sr][sc] = 0
        changed = True
        while changed:
            changed = False
            for r in range(rows):
                for c in range(cols):
                    if grid[r][c] != ".":
                        continue
                    for dr, dc in steps:
                        nr, nc = r + dr, c + dc
                        if not (0 <= nr < rows and 0 <= nc < cols) or want[nr][nc] < 0:
                            continue
                        if want[r][c] < 0 or want[nr][nc] + 1 < want[r][c]:
                            want[r][c] = want[nr][nc] + 1
                            changed = True
        assert gridDistances(grid, sr, sc) == want, f"gridDistances from ({sr}, {sc}) on {grid}"
        # Regions: label propagation (each open cell takes the smallest index in its region).
        label = [[r * cols + c if grid[r][c] == "." else -1 for c in range(cols)] for r in range(rows)]
        changed = True
        while changed:
            changed = False
            for r in range(rows):
                for c in range(cols):
                    if label[r][c] < 0:
                        continue
                    for dr, dc in steps:
                        nr, nc = r + dr, c + dc
                        if not (0 <= nr < rows and 0 <= nc < cols) or label[nr][nc] < 0:
                            continue
                        if label[nr][nc] < label[r][c]:
                            label[r][c] = label[nr][nc]
                            changed = True
        regions = sum(1 for r in range(rows) for c in range(cols) if label[r][c] == r * cols + c)
        assert countRegions(grid) == regions, f"countRegions on {grid}"


# 300 x 300 fully open grid. From (150, 77) the distance to (r, c) is |r-150| + |c-77|, and the
# whole grid is a single region. A per-cell BFS (O((rows*cols)^2)) does not finish in time.
N, SR, SC = 300, 150, 77


def test_large_grid_distances():
    grid = ["." * N] * N
    want = [[abs(r - SR) + abs(c - SC) for c in range(N)] for r in range(N)]
    with assert_fast(2.0):
        got = gridDistances(grid, SR, SC)
    assert got == want


def test_large_grid_regions():
    grid = ["." * N] * N
    with assert_fast(2.0):
        got = countRegions(grid)
    assert got == 1
