from build_tree_pre_in import buildTree
from dsa_helpers import TreeNode, build_tree, to_level_order, build_balanced_bst, rand_int, rng, assert_fast

INT_MIN = -(2**31)
INT_MAX = 2**31 - 1


def pre_of(n, out):
    if n is None:
        return
    out.append(n.val)
    pre_of(n.left, out)
    pre_of(n.right, out)


def in_of(n, out):
    if n is None:
        return
    in_of(n.left, out)
    out.append(n.val)
    in_of(n.right, out)


def random_distinct_tree(n):
    # Random tree shape with n nodes; values are a random permutation of distinct numbers.
    if n == 0:
        return None
    vals = list(range(-(n // 2), -(n // 2) + n))
    rng().shuffle(vals)
    root = TreeNode(vals[0])
    nodes = [root]
    while len(nodes) < n:
        p = nodes[rand_int(0, len(nodes) - 1)]
        side = "left" if rand_int(0, 1) else "right"
        if getattr(p, side) is not None:
            continue
        child = TreeNode(vals[len(nodes)])
        setattr(p, side, child)
        nodes.append(child)
    return root


def test_examples():
    assert to_level_order(buildTree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])) == [3, 9, 20, None, None, 15, 7]
    assert to_level_order(buildTree([1], [1])) == [1]
    assert to_level_order(buildTree([1, 2, 3], [3, 2, 1])) == [1, 2, None, 3]


def test_empty_input():
    assert buildTree([], []) is None


def test_single_node():
    t = buildTree([-5], [-5])
    assert t is not None, "expected a single node, got None"
    assert t.val == -5
    assert t.left is None
    assert t.right is None


def test_left_only_chain():
    assert to_level_order(buildTree([1, 2, 3, 4], [4, 3, 2, 1])) == [1, 2, None, 3, None, 4]


def test_right_only_chain():
    assert to_level_order(buildTree([1, 2, 3, 4], [1, 2, 3, 4])) == [1, None, 2, None, 3, None, 4]


def test_zigzag():
    # 1 -> right 2 -> left 3 -> right 4
    assert to_level_order(buildTree([1, 2, 3, 4], [1, 3, 4, 2])) == [1, None, 2, 3, None, None, 4]


def test_extreme_values():
    assert to_level_order(buildTree([0, INT_MIN, INT_MAX], [INT_MIN, 0, INT_MAX])) == [0, INT_MIN, INT_MAX]


def test_randomized_round_trip():
    for _ in range(200):
        t = random_distinct_tree(rand_int(0, 30))
        pre, ino = [], []
        pre_of(t, pre)
        in_of(t, ino)
        assert to_level_order(buildTree(pre, ino)) == to_level_order(t)


def test_large_input():
    # Balanced tree of 10^5 nodes (depth about 17), so recursion is fine.
    n = 100_000
    t = build_balanced_bst(list(range(n)))
    pre, ino = [], []
    pre_of(t, pre)
    in_of(t, ino)
    expected = to_level_order(t)
    with assert_fast(2.0):
        rebuilt = buildTree(pre, ino)
    assert rebuilt is not None, "expected the rebuilt tree, got None"
    ok = to_level_order(rebuilt) == expected  # (not asserted inline: 10^5 values would be printed)
    assert ok, "rebuilt tree differs from the original (level order not printed: 10^5 values)"
