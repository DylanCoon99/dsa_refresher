import pytest

from validate_bst import isValidBST
from dsa_helpers import TreeNode, build_tree, build_chain, find_node, rand_int

INT_MIN = -(2**31)
INT_MAX = 2**31 - 1


def inorder_vals(n, out):
    if n is None:
        return
    inorder_vals(n.left, out)
    out.append(n.val)
    inorder_vals(n.right, out)


def brute_valid(root):
    # Reference: a tree is a strict BST exactly when its inorder sequence is strictly increasing.
    v = []
    inorder_vals(root, v)
    return all(v[i - 1] < v[i] for i in range(1, len(v)))


def random_tree(n, lo, hi):
    root = TreeNode(rand_int(lo, hi))
    nodes = [root]
    while len(nodes) < n:
        p = nodes[rand_int(0, len(nodes) - 1)]
        side = "left" if rand_int(0, 1) else "right"
        if getattr(p, side) is not None:
            continue
        child = TreeNode(rand_int(lo, hi))
        setattr(p, side, child)
        nodes.append(child)
    return root


def random_bst(sorted_vals, lo, hi):
    # Random valid BST: random shape by recursive random split.
    if lo > hi:
        return None
    mid = rand_int(lo, hi)
    return TreeNode(sorted_vals[mid], random_bst(sorted_vals, lo, mid - 1), random_bst(sorted_vals, mid + 1, hi))


def test_examples():
    assert isValidBST(build_tree([2, 1, 3])) is True
    assert isValidBST(build_tree([5, 1, 4, None, None, 3, 6])) is False
    assert isValidBST(build_tree([2, 2, 3])) is False


def test_empty_tree_and_single_node():
    assert isValidBST(None) is True
    assert isValidBST(build_tree([0])) is True


def test_grandchild_breaks_the_roots_bound():
    assert isValidBST(build_tree([5, 1, 4, None, None, 3, 6])) is False
    assert isValidBST(build_tree([10, 5, 15, None, None, 6, 20])) is False  # 6 < 10 in the right subtree
    assert isValidBST(build_tree([10, 5, 15, 2, 12])) is False  # 12 > 10 in the left subtree


def test_node_equal_to_its_parent():
    assert isValidBST(build_tree([1, 1])) is False
    assert isValidBST(build_tree([1, None, 1])) is False
    assert isValidBST(build_tree([2, 2, 3])) is False


def test_node_equal_to_an_ancestor_not_its_parent():
    assert isValidBST(build_tree([5, 4, 6, None, None, 5, 7])) is False
    assert isValidBST(build_tree([5, 3, 8, 1, 5])) is False


def test_valid_trees():
    assert isValidBST(build_tree([3, 1, 5, 0, 2, 4, 6])) is True
    assert isValidBST(build_tree([5, 3, 8, None, 4, 6])) is True
    assert isValidBST(build_tree([1, None, 2, None, 3])) is True


def test_int_min_and_int_max_values():
    assert isValidBST(build_tree([INT_MAX])) is True
    assert isValidBST(build_tree([INT_MIN])) is True
    assert isValidBST(build_tree([INT_MIN, None, INT_MAX])) is True
    assert isValidBST(build_tree([0, INT_MIN, INT_MAX])) is True
    assert isValidBST(build_tree([INT_MAX, INT_MAX])) is False
    assert isValidBST(build_tree([INT_MIN, INT_MIN])) is False
    assert isValidBST(build_tree([INT_MAX, None, INT_MAX])) is False


def test_skewed_trees_of_450_nodes():
    # 450 nodes (not 1000 as in C++): leaves room for about two Python frames per recursion level.
    assert isValidBST(build_chain(450)) is True  # 0, 1, 2, ... going right
    bad = build_chain(450)
    find_node(bad, 300).val = 3  # breaks the increasing order deep down
    assert isValidBST(bad) is False


def test_randomized_arbitrary_trees_vs_inorder_check():
    for _ in range(300):
        t = random_tree(rand_int(1, 8), 0, 6)
        assert isValidBST(t) == brute_valid(t)


def test_randomized_bsts_with_one_node_overwritten():
    for _ in range(200):
        n = rand_int(1, 25)
        vals = []
        v = rand_int(-30, 0)
        for _ in range(n):
            vals.append(v)
            v += rand_int(1, 4)
        t = random_bst(vals, 0, n - 1)
        assert isValidBST(t) is True
        # Overwrite one random node with a random nearby value; compare with the reference.
        victim = find_node(t, vals[rand_int(0, n - 1)])
        victim.val = rand_int(-30, 80)
        assert isValidBST(t) == brute_valid(t)
