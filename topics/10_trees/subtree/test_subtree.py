from subtree import isSubtree
from dsa_helpers import build_tree, build_chain


def test_examples():
    assert isSubtree(build_tree([3, 4, 5, 1, 2]), build_tree([4, 1, 2])) is True
    assert isSubtree(build_tree([3, 4, 5, 1, 2, None, None, None, None, 0]), build_tree([4, 1, 2])) is False
    assert isSubtree(build_tree([1, 1]), build_tree([1])) is True


def test_sub_root_equals_root():
    assert isSubtree(build_tree([1, 2, 3]), build_tree([1, 2, 3])) is True


def test_sub_root_is_a_single_leaf_of_root():
    assert isSubtree(build_tree([1, 2, 3]), build_tree([3])) is True
    assert isSubtree(build_tree([1, 2, 3]), build_tree([4])) is False


def test_matching_node_has_extra_descendants_below_it():
    # Node 2 in root has a child 9; subRoot is the bare node 2.
    assert isSubtree(build_tree([1, 2, 3, 9]), build_tree([2])) is False
    # Deeper: the extra descendant is a grandchild.
    assert isSubtree(build_tree([1, 2, None, 3, None, 4]), build_tree([2, 3])) is False


def test_sub_root_larger_than_root():
    assert isSubtree(build_tree([1]), build_tree([1, 1])) is False


def test_same_values_different_shape():
    assert isSubtree(build_tree([1, 2, 3]), build_tree([1, None, 2])) is False
    assert isSubtree(build_tree([5, 1, None, None, 2]), build_tree([1, 2])) is False


def test_duplicate_values_first_node_with_the_value_is_not_the_match():
    # root: 1 -> left 1 -> left 2.  subRoot: 1 -> left 2.  The root has value 1 but is not a match;
    # its left child is.
    assert isSubtree(build_tree([1, 1, None, 2]), build_tree([1, 2])) is True
    # No node matches 1 -> right 2 even though 1 and 2 both occur.
    assert isSubtree(build_tree([1, 1, None, 2]), build_tree([1, None, 2])) is False


def test_all_values_equal():
    assert isSubtree(build_tree([7, 7, 7, 7, 7]), build_tree([7, 7, 7])) is True
    assert isSubtree(build_tree([7, 7, 7, 7, 7]), build_tree([7, 7, None, 7])) is False


def test_deep_match_at_the_bottom_of_a_long_chain():
    # 450 nodes (not 1000 as in C++): leaves room for about two Python frames per recursion level.
    root = build_chain(450)  # 0 -> 1 -> ... -> 449 (right chain)
    # subRoot is an independent copy of the last three nodes.
    assert isSubtree(root, build_tree([447, None, 448, None, 449])) is True
    assert isSubtree(root, build_tree([447, None, 448])) is False
