from same_tree import isSameTree
from dsa_helpers import build_tree, build_chain

INT_MIN = -(2**31)
INT_MAX = 2**31 - 1


def test_examples():
    assert isSameTree(build_tree([1, 2, 3]), build_tree([1, 2, 3])) is True
    assert isSameTree(build_tree([1, 2]), build_tree([1, None, 2])) is False
    assert isSameTree(None, None) is True


def test_one_tree_is_none():
    assert isSameTree(build_tree([1]), None) is False
    assert isSameTree(None, build_tree([1])) is False


def test_same_object():
    t = build_tree([1, 2, 3])
    assert isSameTree(t, t) is True


def test_same_values_different_shape():
    assert isSameTree(build_tree([1, 2, 3, 4]), build_tree([1, 2, 3, None, 4])) is False
    assert isSameTree(build_tree([1, 2, None, 3]), build_tree([1, None, 2, None, 3])) is False


def test_same_shape_one_different_value():
    assert isSameTree(build_tree([1, 2, 3, 4, 5]), build_tree([1, 2, 3, 4, 6])) is False
    assert isSameTree(build_tree([1, 2, 3]), build_tree([1, 3, 2])) is False


def test_equal_larger_trees_negative_and_extreme_values():
    spec = [INT_MIN, 0, INT_MAX, None, -1]
    assert isSameTree(build_tree(spec), build_tree(spec)) is True


def test_two_separate_450_node_chains():
    # 450 (not 1000 as in C++): leaves room for about two Python frames per recursion level.
    assert isSameTree(build_chain(450), build_chain(450)) is True
    assert isSameTree(build_chain(450), build_chain(449)) is False
