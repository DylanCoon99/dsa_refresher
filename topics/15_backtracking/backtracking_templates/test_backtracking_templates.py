import itertools
import math

import pytest

from backtracking_templates import allSubsets, allPermutations, allCombinations
from dsa_helpers import rng, rand_int


# Sort only the outer list: used when the order inside each result matters.
def outer_sorted(rows):
    return sorted(rows)


def has_duplicates(rows):
    return len({tuple(r) for r in rows}) != len(rows)


def brute_subsets(items):
    n = len(items)
    return [[items[i] for i in range(n) if mask >> i & 1] for mask in range(1 << n)]


def brute_permutations(items):
    return [list(p) for p in itertools.permutations(sorted(items))]


def brute_combinations(n, k):
    return [list(c) for c in itertools.combinations(range(1, n + 1), k)]


def distinct_items(n):
    pool = list(range(-100, 101))
    rng().shuffle(pool)
    return pool[:n]


def test_examples():
    assert outer_sorted(allSubsets([1, 2, 3])) == [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
    assert outer_sorted(allPermutations([1, 2, 3])) == [
        [1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    assert outer_sorted(allCombinations(4, 2)) == [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]


def test_empty_items():
    assert allSubsets([]) == [[]]
    assert allPermutations([]) == [[]]


def test_single_item():
    assert outer_sorted(allSubsets([7])) == [[], [7]]
    assert allPermutations([7]) == [[7]]


def test_k_equals_zero():
    assert allCombinations(5, 0) == [[]]
    assert allCombinations(0, 0) == [[]]


def test_k_equals_n_gives_one_combination():
    assert allCombinations(4, 4) == [[1, 2, 3, 4]]


def test_k_equals_one():
    assert outer_sorted(allCombinations(3, 1)) == [[1], [2], [3]]


def test_subsets_keep_items_relative_order():
    # Items are not sorted, so each subset must follow the order of `items`.
    assert outer_sorted(allSubsets([3, -1, 2])) == outer_sorted(
        [[], [3], [-1], [2], [3, -1], [3, 2], [-1, 2], [3, -1, 2]])


def test_negative_items_in_permutations():
    assert outer_sorted(allPermutations([-2, 0, 5])) == [
        [-2, 0, 5], [-2, 5, 0], [0, -2, 5], [0, 5, -2], [5, -2, 0], [5, 0, -2]]


@pytest.mark.parametrize("n", range(9))
def test_counts_and_no_duplicates(n):
    items = list(range(1, n + 1))

    subs = allSubsets(items)
    assert len(subs) == 1 << n, f"subsets of {n} items: expected {1 << n}, got {len(subs)}"
    assert not has_duplicates(subs), "allSubsets returned a duplicate"

    perms = allPermutations(items)
    assert len(perms) == math.factorial(n), f"permutations of {n} items: expected {math.factorial(n)}, got {len(perms)}"
    assert not has_duplicates(perms), "allPermutations returned a duplicate"

    for k in range(n + 1):
        combs = allCombinations(n, k)
        assert len(combs) == math.comb(n, k), f"C({n},{k}): expected {math.comb(n, k)}, got {len(combs)}"
        assert not has_duplicates(combs), f"allCombinations({n}, {k}) returned a duplicate"


def test_randomized_vs_brute_force():
    for _ in range(80):
        items = distinct_items(rand_int(0, 7))

        # Subsets: order inside each subset is the items' order, so only the outer list is sorted.
        subs = allSubsets(items)
        assert not has_duplicates(subs), f"duplicate subset for {items}"
        assert outer_sorted(subs) == outer_sorted(brute_subsets(items)), f"allSubsets({items})"

        # Permutations: inner order matters, outer is sorted.
        perms = allPermutations(items)
        assert not has_duplicates(perms), f"duplicate permutation for {items}"
        assert outer_sorted(perms) == outer_sorted(brute_permutations(items)), f"allPermutations({items})"

        m = rand_int(0, 8)
        k = rand_int(0, m)
        combs = allCombinations(m, k)
        assert not has_duplicates(combs), f"duplicate combination for ({m}, {k})"
        assert outer_sorted(combs) == outer_sorted(brute_combinations(m, k)), f"allCombinations({m}, {k})"
