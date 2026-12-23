import itertools

from permutations import permute
from dsa_helpers import rng, rand_int


# Order inside a permutation matters, so only the outer list is sorted.
def outer_sorted(rows):
    return sorted(rows)


def has_duplicates(rows):
    return len({tuple(r) for r in rows}) != len(rows)


def brute(nums):
    return [list(p) for p in itertools.permutations(sorted(nums))]


def check_perms(nums):
    got = permute(list(nums))
    assert not has_duplicates(got), f"duplicate permutation for {nums}"
    assert outer_sorted(got) == brute(nums), f"permute({nums})"


def test_examples():
    assert outer_sorted(permute([1, 2, 3])) == [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    assert outer_sorted(permute([0, 1])) == [[0, 1], [1, 0]]
    assert permute([1]) == [[1]]


def test_n_equals_one():
    assert permute([-4]) == [[-4]]


def test_negatives_and_unsorted_input():
    check_perms([3, -1, 0, -7])


def test_n_equals_six_gives_720_distinct_permutations():
    got = permute([1, 2, 3, 4, 5, 6])
    assert len(got) == 720
    assert not has_duplicates(got)
    check_perms([1, 2, 3, 4, 5, 6])


def test_randomized_vs_brute_force():
    for _ in range(200):
        pool = list(range(-10, 11))
        rng().shuffle(pool)
        check_perms(pool[:rand_int(1, 6)])
