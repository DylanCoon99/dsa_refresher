import pytest

from dsa_helpers import rand_int
from insert_interval import insert


# Closed intervals on a tiny range. Cell 2x stands for the point x and cell 2x+1 for the gap after it,
# so touching intervals share a cell and merge, while a gap of one leaves a cell uncovered.
# Maximal runs of covered cells are the merged intervals.
def brute(intervals, add, rng_end):
    cov = [False] * (2 * rng_end + 2)
    for a, b in intervals + [add]:
        for c in range(2 * a, 2 * b + 1):
            cov[c] = True
    out = []
    c = 0
    while c < len(cov):
        if not cov[c]:
            c += 1
            continue
        e = c
        while e + 1 < len(cov) and cov[e + 1]:
            e += 1
        out.append([c // 2, e // 2])
        c = e + 1
    return out


def test_examples():
    assert insert([[1, 3], [6, 9]], [2, 5]) == [[1, 5], [6, 9]]
    assert insert([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]) == [[1, 2], [3, 10], [12, 16]]
    assert insert([], [5, 7]) == [[5, 7]]


@pytest.mark.parametrize(
    "intervals, new, expected",
    [
        ([], [1, 1], [[1, 1]]),
        ([[5, 6], [8, 9]], [1, 2], [[1, 2], [5, 6], [8, 9]]),
        ([[1, 2], [4, 5]], [7, 8], [[1, 2], [4, 5], [7, 8]]),
        ([[1, 2], [8, 9]], [4, 5], [[1, 2], [4, 5], [8, 9]]),
        ([[2, 3], [5, 6], [8, 9]], [0, 20], [[0, 20]]),
        ([[2, 3]], [2, 3], [[2, 3]]),
        ([[1, 3], [6, 9]], [3, 4], [[1, 4], [6, 9]]),
        ([[1, 3], [6, 9]], [4, 6], [[1, 3], [4, 9]]),
        ([[1, 3], [6, 9]], [3, 6], [[1, 9]]),
        ([[1, 3], [6, 9]], [4, 5], [[1, 3], [4, 5], [6, 9]]),
        ([[1, 10]], [3, 4], [[1, 10]]),
        ([[1, 3], [5, 7]], [4, 4], [[1, 3], [4, 4], [5, 7]]),
    ],
    ids=[
        "empty list",
        "inserted before all",
        "inserted after all",
        "inserted in a gap",
        "swallowing everything",
        "identical to the only interval",
        "touching on the left merges",
        "touching on the right merges",
        "touching both neighbours merges all three",
        "a gap of one keeps intervals apart",
        "inside an existing interval",
        "single-point new interval",
    ],
)
def test_edge_cases(intervals, new, expected):
    assert insert(intervals, new) == expected


def test_randomized_vs_brute_force():
    for trial in range(300):
        # Sorted intervals separated by gaps of at least 1 (so none touch).
        intervals = []
        cur = rand_int(0, 2)
        for _ in range(rand_int(0, 6)):
            s = cur + rand_int(1, 3)
            e = s + rand_int(0, 3)
            intervals.append([s, e])
            cur = e
        a, b = rand_int(0, cur + 4), rand_int(0, cur + 4)
        if a > b:
            a, b = b, a
        expected = brute(intervals, [a, b], cur + 5)
        got = insert([iv[:] for iv in intervals], [a, b])
        assert got == expected, f"trial {trial}: intervals={intervals} new={[a, b]}"
