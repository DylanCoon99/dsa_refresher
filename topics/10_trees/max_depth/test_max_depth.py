from max_depth import maxDepth
from dsa_helpers import TreeNode, build_tree, build_chain, build_balanced_bst


def test_examples():
    assert maxDepth(build_tree([3, 9, 20, None, None, 15, 7])) == 3
    assert maxDepth(build_tree([1, None, 2])) == 2
    assert maxDepth(None) == 0


def test_single_node():
    assert maxDepth(build_tree([-4])) == 1


def test_uneven_tree_deepest_path_is_1_2_4_6_7():
    assert maxDepth(build_tree([1, 2, 3, 4, None, None, 5, 6, None, None, None, 7])) == 5


def test_right_skewed_tree_of_450_nodes():
    # 450 (not 1000 as in C++): leaves room for about two Python frames per recursion level.
    assert maxDepth(build_chain(450)) == 450


def test_left_skewed_tree_of_450_nodes():
    root = None
    for i in range(450):
        root = TreeNode(i, root, None)
    assert maxDepth(root) == 450


def test_zigzag_tree_of_450_nodes():
    root = TreeNode(0)
    cur = root
    for i in range(1, 450):
        nxt = TreeNode(i)
        if i % 2:
            cur.left = nxt
        else:
            cur.right = nxt
        cur = nxt
    assert maxDepth(root) == 450


def test_balanced_tree():
    assert maxDepth(build_balanced_bst(list(range(1023)))) == 10  # perfect tree with 2^10 - 1 nodes
