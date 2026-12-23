import pytest

from dsa_helpers import rand_int
from min_arrows import findMinArrowShots

INT_MIN = -(2**31)
INT_MAX = 2**31 - 1


# Spans use small codes 0..9. An arrow can be placed at any code; try every subset of the 10 codes
# and keep the smallest one that hits every span (a span [a,b] is hit iff an arrow code is in [a,b]).
def brute(v):
    best = len(v)
    for mask in range(1 << 10):
        if all(any(mask >> c & 1 for c in range(a, b + 1)) for a, b in v):
            best = min(best, bin(mask).count("1"))
    return best


# Order-preserving map of codes 0..9 onto extreme coordinates: 0..4 near INT_MIN, 5..9 near INT_MAX.
def extreme(code):
    return INT_MIN + code if code < 5 else INT_MAX - 9 + code


def test_examples():
    assert findMinArrowShots([[10, 16], [2, 8], [1, 6], [7, 12]]) == 2
    assert findMinArrowShots([[1, 2], [3, 4], [5, 6], [7, 8]]) == 4
    assert findMinArrowShots([[1, 2], [2, 3], [3, 4], [4, 5]]) == 2


@pytest.mark.parametrize(
    "points, expected",
    [
        ([], 0),
        ([[3, 9]], 1),
        ([[1, 2], [2, 3]], 1),  # touching balloons share one arrow (closed)
        ([[2, 3], [1, 2]], 1),
        ([[1, 2], [3, 4]], 2),  # a gap of one needs two arrows
        ([[4, 4]] * 5, 1),  # identical balloons
        ([[1, 10], [2, 9], [3, 8]], 1),  # nested balloons
        ([[INT_MIN, INT_MAX]], 1),
        ([[INT_MIN, INT_MIN], [INT_MAX, INT_MAX]], 2),
        ([[INT_MAX, INT_MAX], [INT_MIN, INT_MIN]], 2),
        ([[INT_MIN, 0], [0, INT_MAX], [INT_MIN, INT_MAX]], 1),
        ([[INT_MIN, -1], [1, INT_MAX]], 2),
        ([[INT_MAX - 1, INT_MAX], [INT_MIN, INT_MIN + 1], [INT_MIN + 1, 5]], 2),
    ],
    ids=[
        "empty",
        "single balloon",
        "touching balloons share an arrow",
        "touching balloons, reversed order",
        "gap of one",
        "identical balloons",
        "nested balloons",
        "full range: one balloon",
        "full range: two far-apart points",
        "full range: two far-apart points, reversed",
        "full range: wide balloons that overlap",
        "full range: wide balloons that do not overlap",
        "full range: negative to positive, reversed order",
    ],
)
def test_edge_cases(points, expected):
    assert findMinArrowShots(points) == expected


def test_randomized_vs_brute_force():
    for trial in range(300):
        codes = []
        for _ in range(rand_int(1, 8)):
            a, b = rand_int(0, 9), rand_int(0, 9)
            if a > b:
                a, b = b, a
            codes.append([a, b])
        expected = brute(codes)
        assert findMinArrowShots([c[:] for c in codes]) == expected, f"trial {trial}: codes={codes}"
        wide = [[extreme(a), extreme(b)] for a, b in codes]
        assert findMinArrowShots(wide) == expected, f"trial {trial} (extreme coordinates): codes={codes}"
