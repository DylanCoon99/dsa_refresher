import pytest

from dsa_helpers import assert_fast, rand_int, rng
from merge_intervals import merge


# Closed intervals on a tiny range. Cell 2x stands for the point x and cell 2x+1 for the gap after it,
# so [1,4] covers cells 2..8 and [4,5] covers 8..10 (they share cell 8 and merge), while [1,4] and
# [5,6] leave cell 9 uncovered (they stay separate). Maximal runs of covered cells are the answer.
def brute(intervals, rng_end):
    cov = [False] * (2 * rng_end + 2)
    for a, b in intervals:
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
    assert merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert merge([[1, 4], [4, 5]]) == [[1, 5]]
    assert merge([[8, 10], [1, 3], [2, 4]]) == [[1, 4], [8, 10]]


@pytest.mark.parametrize(
    "intervals, expected",
    [
        ([], []),
        ([[3, 7]], [[3, 7]]),
        ([[5, 5]], [[5, 5]]),  # single point interval
        ([[1, 4], [4, 5]], [[1, 5]]),  # touching merges (closed)
        ([[4, 5], [1, 4]], [[1, 5]]),
        ([[1, 4], [5, 6]], [[1, 4], [5, 6]]),  # a gap of one keeps them apart
        ([[1, 10], [2, 3], [4, 5]], [[1, 10]]),  # containment
        ([[2, 3], [1, 10]], [[1, 10]]),
        ([[15, 18], [2, 6], [8, 10], [1, 3]], [[1, 6], [8, 10], [15, 18]]),  # unsorted input
        ([[2, 4], [2, 4], [2, 4]], [[2, 4]]),  # duplicates
        ([[1, 2], [1, 9], [1, 5]], [[1, 9]]),  # same start, different ends
        ([[1, 10], [2, 4], [5, 7], [12, 13]], [[1, 10], [12, 13]]),  # later interval ends before the current one
        ([[10**9, 10**9], [0, 0]], [[0, 0], [10**9, 10**9]]),  # large coordinates
    ],
    ids=[
        "empty",
        "single interval",
        "single point interval",
        "touching merges",
        "touching merges, reversed order",
        "gap of one",
        "containment",
        "containment, reversed order",
        "unsorted input",
        "duplicates",
        "same start, different ends",
        "later interval ends before the current one",
        "large coordinates",
    ],
)
def test_edge_cases(intervals, expected):
    assert merge(intervals) == expected


def test_randomized_vs_brute_force():
    size = 25
    for trial in range(300):
        intervals = []
        for _ in range(rand_int(1, 8)):
            a, b = rand_int(0, size), rand_int(0, size)
            if a > b:
                a, b = b, a
            intervals.append([a, b])
        expected = brute(intervals, size)
        got = merge([iv[:] for iv in intervals])
        assert got == expected, f"trial {trial}: intervals={intervals}"


def test_large_input():
    # 10^5 intervals in total, shuffled:
    #  - a chain [2i, 2i+2] for i < n/2: each touches the next, so they merge into one [0, n];
    #  - n/2 pairwise disjoint intervals [200000 + 3j, 200000 + 3j + 1], which stay as they are.
    n = 100_000
    intervals = [[2 * i, 2 * i + 2] for i in range(n // 2)]
    expected = [[0, n]]
    for j in range(n // 2):
        intervals.append([200_000 + 3 * j, 200_000 + 3 * j + 1])
        expected.append([200_000 + 3 * j, 200_000 + 3 * j + 1])
    rng().shuffle(intervals)
    with assert_fast(2.0):
        got = merge(intervals)
    assert got == expected
