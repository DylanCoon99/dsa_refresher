from invert_tree import invertTree
from dsa_helpers import TreeNode, build_tree, to_level_order, build_chain, rand_int


def mirror_copy(n):
    # Reference: build the mirror from scratch (never touches the input).
    if n is None:
        return None
    return TreeNode(n.val, mirror_copy(n.right), mirror_copy(n.left))


def random_tree(n, lo, hi):
    if n == 0:
        return None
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


def test_examples():
    assert to_level_order(invertTree(build_tree([4, 2, 7, 1, 3, 6, 9]))) == [4, 7, 2, 9, 6, 3, 1]
    assert to_level_order(invertTree(build_tree([1, 2]))) == [1, None, 2]
    assert invertTree(None) is None


def test_single_node():
    r = invertTree(build_tree([9]))
    assert r is not None, "expected the single node back, got None"
    assert r.val == 9
    assert r.left is None
    assert r.right is None


def test_asymmetric_tree():
    t = build_tree([1, 2, 3, None, 4, 5, None, None, None, 6])
    assert to_level_order(invertTree(t)) == [1, 3, 2, None, 5, 4, None, None, 6]


def test_left_chain_becomes_right_chain():
    t = build_tree([1, 2, None, 3, None, 4])
    assert to_level_order(invertTree(t)) == [1, None, 2, None, 3, None, 4]


def test_randomized_vs_mirror_copy():
    for _ in range(200):
        t = random_tree(rand_int(0, 30), -9, 9)
        expected = mirror_copy(t)
        assert to_level_order(invertTree(t)) == to_level_order(expected)


def test_deep_chain():
    # 450 (not 1000 as in C++): leaves room for about two Python frames per recursion level.
    r = invertTree(build_chain(450))
    depth = 0
    n = r
    while n is not None:
        assert n.right is None, f"node {n.val} still has a right child"
        assert n.val == depth, f"expected {depth} at depth {depth}, got {n.val}"
        depth += 1
        n = n.left
    assert depth == 450
