import pytest

from dsa_helpers import assert_fast, rand_int, rng
from non_overlapping_intervals import eraseOverlapIntervals


# Try every subset, keep the largest one whose members pairwise do not overlap (half-open),
# and return n minus its size. Fine for n <= 12.
def brute(v):
    n = len(v)
    best_kept = 0
    for mask in range(1 << n):
        chosen = [v[i] for i in range(n) if mask >> i & 1]
        if all(not (a[0] < b[1] and b[0] < a[1]) for i, a in enumerate(chosen) for b in chosen[i + 1 :]):
            best_kept = max(best_kept, len(chosen))
    return n - best_kept


def test_examples():
    assert eraseOverlapIntervals([[1, 2], [2, 3], [3, 4], [1, 3]]) == 1
    assert eraseOverlapIntervals([[1, 2], [1, 2], [1, 2]]) == 2
    assert eraseOverlapIntervals([[1, 2], [2, 3]]) == 0


@pytest.mark.parametrize(
    "intervals, expected",
    [
        ([], 0),
        ([[4, 9]], 0),
        ([[1, 2], [2, 3]], 0),  # touching intervals both stay
        ([[3, 4], [1, 2], [2, 3]], 0),
        ([[5, 8]] * 7, 6),  # all identical removes n - 1
        ([[1, 2], [1, 2]], 1),
        ([[1, 10], [2, 3], [4, 5], [6, 7]], 1),  # nested: remove the big one
        ([[1, 10], [2, 9], [3, 8], [4, 7]], 3),  # nested chain
        ([[5, 6], [1, 3], [2, 4], [3, 5]], 1),  # unsorted input
        # Sorting by start and keeping [0,100) first would keep 1 interval; the best keeps 3.
        ([[0, 100], [1, 2], [3, 4], [5, 6]], 1),
        # [4,7) is the shortest but overlaps both [1,5) and [6,10), which do not overlap each other:
        # keeping the shortest first keeps 1, the best keeps 2.
        ([[1, 5], [4, 7], [6, 10]], 1),
        ([[0, 10**9], [0, 500_000_000], [500_000_000, 10**9]], 1),  # large coordinates
    ],
    ids=[
        "empty",
        "single interval",
        "touching intervals both stay",
        "touching intervals, unsorted",
        "all identical (seven)",
        "all identical (two)",
        "nested: remove the big one",
        "nested chain",
        "unsorted input",
        "earliest start is the wrong greedy key",
        "shortest first is the wrong greedy key",
        "large coordinates",
    ],
)
def test_edge_cases(intervals, expected):
    assert eraseOverlapIntervals(intervals) == expected


def test_randomized_vs_brute_force():
    for trial in range(200):
        intervals = []
        for _ in range(rand_int(1, 11)):
            a = rand_int(0, 12)
            intervals.append([a, a + rand_int(1, 5)])
        expected = brute(intervals)
        got = eraseOverlapIntervals([iv[:] for iv in intervals])
        assert got == expected, f"trial {trial}: intervals={intervals}"


def test_large_input():
    n = 100_000
    # [i, i+2): neighbours overlap, i and i+2 touch. The most that can be kept is every other one
    # (0-2, 2-4, ...): n/2 = 50000, so n/2 = 50000 are removed.
    chain = [[i, i + 2] for i in range(n)]
    rng().shuffle(chain)
    with assert_fast(2.0):
        got = eraseOverlapIntervals(chain)
    assert got == n // 2

    # All identical: keep one, remove n - 1.
    same = [[7, 9] for _ in range(n)]
    with assert_fast(2.0):
        got = eraseOverlapIntervals(same)
    assert got == n - 1
