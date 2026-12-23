import pytest

from kth_smallest_bst import kthSmallest
from dsa_helpers import build_tree, build_chain, build_balanced_bst, rand_int

INT_MIN = -(2**31)
INT_MAX = 2**31 - 1


def test_examples():
    assert kthSmallest(build_tree([3, 1, 4, None, 2]), 1) == 1
    t = build_tree([5, 3, 6, 2, 4, None, None, 1])
    assert kthSmallest(t, 3) == 3
    assert kthSmallest(t, 6) == 6


def test_single_node():
    assert kthSmallest(build_tree([7]), 1) == 7


def test_k_1_is_the_leftmost_node_k_n_the_rightmost():
    t = build_tree([8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13])
    assert kthSmallest(t, 1) == 1
    assert kthSmallest(t, 9) == 14


@pytest.mark.parametrize("k", range(1, 7))
def test_every_k_on_an_unbalanced_tree(k):
    t = build_tree([5, 3, 6, 2, 4, None, None, 1])
    assert kthSmallest(t, k) == [1, 2, 3, 4, 5, 6][k - 1]


def test_negative_and_extreme_values():
    t = build_tree([0, INT_MIN, INT_MAX])
    assert kthSmallest(t, 1) == INT_MIN
    assert kthSmallest(t, 2) == 0
    assert kthSmallest(t, 3) == INT_MAX


def test_right_chain_of_450_nodes():
    # 450 nodes (not 1000 as in C++): leaves room for about two Python frames per recursion level.
    t = build_chain(450)
    assert kthSmallest(t, 1) == 0
    assert kthSmallest(t, 450) == 449
    assert kthSmallest(t, 225) == 224


def test_randomized_balanced_bsts():
    for _ in range(200):
        n = rand_int(1, 60)
        vals = []
        v = rand_int(0, 20)
        for _ in range(n):
            vals.append(v)
            v += rand_int(1, 10)
        t = build_balanced_bst(vals)
        k = rand_int(1, n)
        assert kthSmallest(t, k) == vals[k - 1]
