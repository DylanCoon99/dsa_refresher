from diameter import diameterOfBinaryTree
from dsa_helpers import build_tree, build_chain, build_balanced_bst, assert_fast


def test_examples():
    assert diameterOfBinaryTree(build_tree([1, 2, 3, 4, 5])) == 3
    assert diameterOfBinaryTree(build_tree([1, 2])) == 1
    assert diameterOfBinaryTree(build_tree([1])) == 0


def test_empty_tree():
    assert diameterOfBinaryTree(None) == 0


def test_single_node():
    assert diameterOfBinaryTree(build_tree([42])) == 0


def test_longest_path_does_not_pass_through_the_root():
    # Root 1 has a short right side; the long path 8-6-4-2-5-7-9 hangs entirely below the left child.
    t = build_tree([1, 2, 3, 4, 5, None, None, 6, None, None, 7, 8, None, None, 9])
    assert diameterOfBinaryTree(t) == 6


def test_chain():
    # 450 nodes (not 1000 as in C++): leaves room for about two Python frames per recursion level.
    assert diameterOfBinaryTree(build_chain(450)) == 449


def test_path_bends_at_the_root():
    t = build_tree([1, 2, 3, 4, None, None, 5, 6, None, None, 7])
    assert diameterOfBinaryTree(t) == 6


def test_large_input():
    # Balanced tree of 200000 nodes: the root's subtrees have 99999 and 100000 nodes, both 17 levels
    # deep, so the longest leaf-to-leaf path through the root has 17 + 17 = 34 edges.
    n = 200_000
    t = build_balanced_bst(list(range(n)))
    with assert_fast(2.0):
        got = diameterOfBinaryTree(t)
    assert got == 34
