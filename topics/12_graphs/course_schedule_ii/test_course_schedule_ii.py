from itertools import permutations

import pytest

from course_schedule_ii import findOrder
from dsa_helpers import rand_int


# True when `order` lists every course once and puts each prerequisite before its course.
def valid_order(n, prereqs, order):
    if len(order) != n:
        return False
    pos = [-1] * n
    for i, c in enumerate(order):
        if not 0 <= c < n or pos[c] != -1:
            return False
        pos[c] = i
    return all(pos[b] < pos[a] for a, b in prereqs)


def check_possible(n, prereqs):
    got = findOrder(n, prereqs)
    assert valid_order(n, prereqs, got), f"{got!r} is not a valid order of {n} courses for {prereqs}"


def check_impossible(n, prereqs):
    got = findOrder(n, prereqs)
    assert got == [], f"expected [] for a cycle, got {got!r}"


def brute(n, prereqs):
    return any(valid_order(n, prereqs, p) for p in permutations(range(n)))


def test_examples():
    check_possible(2, [[1, 0]])
    assert findOrder(2, [[1, 0]]) == [0, 1]
    check_possible(4, [[1, 0], [2, 0], [3, 1], [3, 2]])
    check_impossible(2, [[1, 0], [0, 1]])


@pytest.mark.parametrize(
    "n, prereqs",
    [
        (5, []),
        (6, [[1, 0], [1, 4]]),
        (4, [[0, 1], [1, 2], [2, 3]]),
        (3, [[1, 0], [1, 0], [2, 1]]),
    ],
    ids=[
        "no prerequisites: isolated courses are all included",
        "some courses isolated, some constrained",
        "prerequisites against the label order",
        "repeated prerequisites",
    ],
)
def test_possible(n, prereqs):
    check_possible(n, prereqs)


@pytest.mark.parametrize(
    "n, prereqs",
    [
        (3, [[1, 0], [2, 1], [0, 2]]),
        (1, [[0, 0]]),
        (3, [[1, 0], [2, 2]]),
        (6, [[1, 0], [3, 2], [4, 3], [2, 4]]),
    ],
    ids=[
        "cycle -> empty",
        "self-dependency -> empty",
        "self-dependency on a later course -> empty",
        "cycle in one component, the rest fine",
    ],
)
def test_impossible(n, prereqs):
    check_impossible(n, prereqs)


def test_single_course():
    assert findOrder(1, []) == [0]


def test_a_chain_has_exactly_one_valid_order():
    assert findOrder(4, [[0, 1], [1, 2], [2, 3]]) == [3, 2, 1, 0]


def test_randomized_vs_permutation_brute_force():
    for _ in range(300):
        n, m = rand_int(1, 7), rand_int(0, 9)
        prereqs = [[rand_int(0, n - 1), rand_int(0, n - 1)] for _ in range(m)]
        if brute(n, prereqs):
            check_possible(n, prereqs)
        else:
            check_impossible(n, prereqs)
