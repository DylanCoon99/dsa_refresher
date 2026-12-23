import time

import pytest

from dsa_helpers import (
    ListNode,
    TreeNode,
    assert_fast,
    build_balanced_bst,
    build_chain,
    build_list,
    build_list_with_cycle,
    build_random_list,
    build_tree,
    edges_to_graph,
    find_node,
    rand_int,
    rand_list,
    rand_string,
    rng,
    to_level_order,
    to_list,
    to_random_spec,
    weighted_edges_to_graph,
)


def test_list_round_trip():
    assert to_list(build_list([1, 2, 3])) == [1, 2, 3]
    assert build_list([]) is None
    assert to_list(None) == []


def test_cyclic_list_fails_instead_of_hanging():
    head = build_list_with_cycle([1, 2, 3], 1)
    assert head.next.next.next is head.next
    with pytest.raises(RuntimeError):
        to_list(head, limit=100)
    assert to_list(build_list_with_cycle([1, 2], -1)) == [1, 2]


def test_random_list_round_trip():
    spec = [(7, -1), (13, 0), (11, 4), (10, 2), (1, 0)]
    assert to_random_spec(build_random_list(spec)) == spec
    assert build_random_list([]) is None


def test_random_list_outside_pointer():
    head = build_random_list([(1, -1), (2, -1)])
    head.random = ListNode(99)
    assert to_random_spec(head) == [(1, -2), (2, -1)]


def test_tree_round_trip():
    lo = [3, 9, 20, None, None, 15, 7]
    assert to_level_order(build_tree(lo)) == lo
    assert to_level_order(build_tree([1, None, 2, None, None])) == [1, None, 2]
    assert build_tree([]) is None
    assert to_level_order(None) == []


def test_cyclic_tree_fails_instead_of_hanging():
    root = build_tree([1, 2])
    root.left.left = root
    with pytest.raises(RuntimeError):
        to_level_order(root, limit=100)


def test_tree_helpers():
    root = build_tree([6, 2, 8, 0, 4, 7, 9])
    assert find_node(root, 4) is not None
    assert find_node(root, 4).val == 4
    assert find_node(root, 5) is None
    chain = build_chain(100000)
    depth = 0
    n = chain
    while n:
        depth += 1
        n = n.right
    assert depth == 100000
    assert to_level_order(build_balanced_bst([1, 2, 3])) == [2, 1, 3]
    assert build_balanced_bst([]) is None


def test_graph_helpers():
    assert edges_to_graph(3, [[0, 1], [1, 2]], False) == [[1], [0, 2], [1]]
    assert edges_to_graph(3, [[0, 1], [1, 2]], True) == [[1], [2], []]
    w = weighted_edges_to_graph(2, [[0, 1, 5]], True)
    assert w[0] == [(1, 5)]
    assert w[1] == []


def test_random_utils_stay_in_range():
    assert all(-5 <= v <= 5 for v in rand_list(1000, -5, 5))
    assert all("a" <= c <= "c" for c in rand_string(1000, "a", "c"))
    assert -3 <= rand_int(-3, 3) <= 3
    assert rng() is rng()


def test_assert_fast_fails_slow_block():
    with pytest.raises(pytest.fail.Exception):
        with assert_fast(0.01):
            time.sleep(0.05)


def test_assert_fast_passes_fast_block():
    with assert_fast(1.0):
        pass
