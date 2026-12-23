import pytest

from h_index import hIndex
from dsa_helpers import rand_int, rand_list


# Try every h from n down to 0; the first one with enough papers is the answer.
def brute(c):
    for h in range(len(c), 0, -1):
        if sum(1 for x in c if x >= h) >= h:
            return h
    return 0


def test_examples():
    assert hIndex([3, 0, 6, 1, 5]) == 3
    assert hIndex([1, 3, 1]) == 1
    assert hIndex([0, 0]) == 0


@pytest.mark.parametrize(
    "citations, expected",
    [
        ([0], 0),
        ([0, 0, 0, 0, 0], 0),
        ([1], 1),
        ([100], 1),
        ([1_000_000_000, 1_000_000_000, 1_000_000_000], 3),
        ([50, 60, 70, 80, 90, 100], 6),
        ([1, 1, 1, 1], 1),
        ([4, 4, 4, 4], 4),
        ([3, 3, 3, 3], 3),
        ([0, 1, 2, 3, 4, 5], 3),
        ([5, 4, 3, 2, 1, 0], 3),
    ],
    ids=[
        "single zero",
        "all zeros",
        "single paper: 1",
        "single paper: 100",
        "all large (1e9): h = n = 3",
        "all large: h = n = 6",
        "all ones",
        "exactly h citations is enough",
        "one just below the threshold",
        "sorted",
        "reversed",
    ],
)
def test_edge_cases(citations, expected):
    assert hIndex(citations) == expected


def test_randomized_vs_brute_force():
    for _ in range(500):
        c = rand_list(rand_int(1, 30), 0, rand_int(1, 35))
        assert hIndex(c) == brute(c), f"citations={c}"
