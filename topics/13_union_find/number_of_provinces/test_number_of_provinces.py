import pytest

from number_of_provinces import findCircleNum
from dsa_helpers import rand_int


# Brute force: flood fill over the matrix from every unvisited city.
def brute(m):
    n = len(m)
    seen = [False] * n
    provinces = 0
    for s in range(n):
        if seen[s]:
            continue
        provinces += 1
        stack = [s]
        seen[s] = True
        while stack:
            u = stack.pop()
            for v in range(n):
                if m[u][v] == 1 and not seen[v]:
                    seen[v] = True
                    stack.append(v)
    return provinces


def identity(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def check(m, expected):
    got = findCircleNum(m)
    assert got == expected, f"findCircleNum({m}) returned {got!r}, expected {expected}"


def test_examples():
    check([[1, 1, 0], [1, 1, 0], [0, 0, 1]], 2)
    check([[1, 0, 0], [0, 1, 0], [0, 0, 1]], 3)
    check([[1]], 1)


@pytest.mark.parametrize("n", [1, 2, 5, 12])
def test_identity_matrix_returns_n(n):
    check(identity(n), n)


@pytest.mark.parametrize("n", [1, 2, 5, 12])
def test_all_ones_returns_1(n):
    check([[1] * n for _ in range(n)], 1)


@pytest.mark.parametrize(
    "m, expected",
    [
        ([[1, 1, 0], [1, 1, 1], [0, 1, 1]], 1),
        ([[1, 1, 0, 0, 0], [1, 1, 1, 0, 0], [0, 1, 1, 1, 0], [0, 0, 1, 1, 0], [0, 0, 0, 0, 1]], 2),
        ([[1, 0, 1, 0], [0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 0, 1]], 2),
    ],
    ids=[
        "connected only through an intermediate city",
        "a chain 0-1-2-3 and a lone city",
        "two pairs with interleaved labels",
    ],
)
def test_edge_cases(m, expected):
    check(m, expected)


def test_randomized_vs_flood_fill():
    for _ in range(300):
        n = rand_int(1, 10)
        m = identity(n)
        for _ in range(rand_int(0, 12)):
            a, b = rand_int(0, n - 1), rand_int(0, n - 1)
            m[a][b] = m[b][a] = 1
        check(m, brute(m))
