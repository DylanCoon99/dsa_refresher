from itertools import permutations

import pytest

from course_schedule import canFinish
from dsa_helpers import rand_int, rng, assert_fast


# Brute force: some ordering of all courses must put every prerequisite first.
def brute(n, prereqs):
    for order in permutations(range(n)):
        pos = [0] * n
        for i, c in enumerate(order):
            pos[c] = i
        if all(pos[b] < pos[a] for a, b in prereqs):
            return True
    return False


def check(n, prereqs, expected):
    got = canFinish(n, prereqs)
    assert got is expected, f"canFinish({n}, {prereqs}) returned {got!r}, expected {expected}"


def test_examples():
    check(2, [[1, 0]], True)
    check(2, [[1, 0], [0, 1]], False)
    check(4, [[1, 0], [2, 0], [3, 1], [3, 2]], True)


@pytest.mark.parametrize(
    "n, prereqs, expected",
    [
        (1, [], True),
        (5, [], True),
        (2, [[0, 1], [1, 0]], False),
        (1, [[0, 0]], False),
        (3, [[1, 0], [2, 2]], False),
        (6, [[1, 0], [2, 1], [3, 2], [4, 3], [5, 4]], True),
        (5, [[1, 0], [2, 1], [3, 2], [4, 3], [0, 4]], False),
        (5, [[1, 0], [3, 4], [4, 3]], False),
        (2, [[1, 0], [1, 0]], True),
        (4, [[1, 0], [2, 0], [3, 1], [3, 2]], True),
    ],
    ids=[
        "no prerequisites, one course",
        "no prerequisites, five courses",
        "2-cycle",
        "self-dependency",
        "self-dependency on a later course",
        "long chain",
        "long cycle",
        "cycle in a component away from course 0",
        "repeated prerequisites",
        "diamond",
    ],
)
def test_edge_cases(n, prereqs, expected):
    check(n, prereqs, expected)


def test_randomized_vs_permutation_brute_force():
    for _ in range(300):
        n, m = rand_int(1, 7), rand_int(0, 9)
        prereqs = [[rand_int(0, n - 1), rand_int(0, n - 1)] for _ in range(m)]
        check(n, prereqs, brute(n, prereqs))


def test_large_input():
    # 10^5 courses in a chain (shuffled labels): perm[i+1] requires perm[i].
    n = 100_000
    perm = list(range(n))
    rng().shuffle(perm)
    chain = [[perm[i + 1], perm[i]] for i in range(n - 1)]
    with assert_fast(2.0):
        got = canFinish(n, chain)
    assert got is True
    # Close the chain into one big cycle: perm[0] now requires perm[n-1].
    chain.append([perm[0], perm[n - 1]])
    with assert_fast(2.0):
        got = canFinish(n, chain)
    assert got is False
