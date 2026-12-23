import pytest

from unique_paths import uniquePaths


# Plain recursion over the first move: obviously correct, exponential, fine for small grids.
def brute(m, n):
    if m == 1 or n == 1:
        return 1
    return brute(m - 1, n) + brute(m, n - 1)


def test_examples():
    assert uniquePaths(3, 7) == 28
    assert uniquePaths(3, 2) == 3
    assert uniquePaths(1, 5) == 1


@pytest.mark.parametrize(
    "m, n, expected",
    [
        (1, 1, 1),
        (1, 100, 1),
        (100, 1, 1),
        (1, 2, 1),
        (2, 9, 9),
        (9, 2, 9),
        (23, 12, 193536720),
        (12, 23, 193536720),
    ],
    ids=["1x1", "1x100", "100x1", "1x2", "2x9", "9x2", "23x12 = C(33, 11)", "12x23"],
)
def test_edge_cases(m, n, expected):
    assert uniquePaths(m, n) == expected


def test_symmetric_in_m_and_n():
    assert uniquePaths(7, 3) == uniquePaths(3, 7)


def test_every_grid_up_to_9x9_vs_brute_force():
    for m in range(1, 10):
        for n in range(1, 10):
            assert uniquePaths(m, n) == brute(m, n), f"uniquePaths({m}, {n})"
