import pytest

from lca_bst import lowestCommonAncestor
from dsa_helpers import build_tree, build_balanced_bst, find_node, rand_int


def path_to(n, target, path):
    if n is None:
        return False
    path.append(n)
    if n is target:
        return True
    if path_to(n.left, target, path) or path_to(n.right, target, path):
        return True
    path.pop()
    return False


def brute_lca(root, p, q):
    # Reference that ignores the BST property: root-to-node path by DFS, then the last shared node.
    a, b = [], []
    path_to(root, p, a)
    path_to(root, q, b)
    ans = None
    for x, y in zip(a, b):
        if x is not y:
            break
        ans = x
    return ans


def lca_vals(t, p_val, q_val):
    return lowestCommonAncestor(t, find_node(t, p_val), find_node(t, q_val))


def tree():
    return build_tree([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5])


def test_examples():
    t = tree()
    assert lca_vals(t, 2, 8) is find_node(t, 6)
    assert lca_vals(t, 2, 4) is find_node(t, 2)
    assert lca_vals(t, 3, 5) is find_node(t, 4)


def test_p_is_an_ancestor_of_q_either_argument_order():
    t = tree()
    assert lca_vals(t, 6, 3) is find_node(t, 6)
    assert lca_vals(t, 3, 6) is find_node(t, 6)
    assert lca_vals(t, 4, 5) is find_node(t, 4)


def test_p_equals_q():
    t = tree()
    assert lca_vals(t, 5, 5) is find_node(t, 5)
    assert lca_vals(t, 6, 6) is find_node(t, 6)


def test_argument_order_does_not_matter():
    t = tree()
    assert lca_vals(t, 9, 0) is find_node(t, 6)
    assert lca_vals(t, 0, 9) is find_node(t, 6)
    assert lca_vals(t, 7, 9) is find_node(t, 8)


def test_single_node():
    one = build_tree([5])
    assert lowestCommonAncestor(one, one, one) is one


def test_negative_values():
    n = build_tree([-1, -5, 3, -7, -3])
    assert lca_vals(n, -7, -3) is find_node(n, -5)
    assert lca_vals(n, -7, 3) is find_node(n, -1)


def test_randomized_vs_path_comparison():
    for _ in range(200):
        n = rand_int(1, 60)
        vals = []
        v = rand_int(-50, 0)
        for _ in range(n):
            vals.append(v)
            v += rand_int(1, 5)
        t = build_balanced_bst(vals)
        p = find_node(t, vals[rand_int(0, n - 1)])
        q = find_node(t, vals[rand_int(0, n - 1)])
        assert p is not None and q is not None
        assert lowestCommonAncestor(t, p, q) is brute_lca(t, p, q)
