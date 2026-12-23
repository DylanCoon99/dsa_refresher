from level_order import levelOrder
from dsa_helpers import TreeNode, build_tree, build_chain, rand_int


def bucket(n, depth, rows):
    if n is None:
        return
    if len(rows) <= depth:
        rows.append([])
    bucket(n.left, depth + 1, rows)  # left before right keeps each row left to right
    rows[depth].append(n.val)
    bucket(n.right, depth + 1, rows)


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
    assert levelOrder(build_tree([3, 9, 20, None, None, 15, 7])) == [[3], [9, 20], [15, 7]]
    assert levelOrder(build_tree([1])) == [[1]]
    assert levelOrder(None) == []


def test_empty_tree_gives_no_rows():
    assert levelOrder(None) == []


def test_single_node():
    assert levelOrder(build_tree([-8])) == [[-8]]


def test_unbalanced_left_chain():
    assert levelOrder(build_tree([1, 2, None, 3, None, 4])) == [[1], [2], [3], [4]]


def test_unbalanced_gaps_inside_a_level():
    # Level 2 holds 4 (child of 2) and 5 (child of 3), in that order.
    t = build_tree([1, 2, 3, 4, None, None, 5, 6, None, None, 7])
    assert levelOrder(t) == [[1], [2, 3], [4, 5], [6, 7]]


def test_right_chain_of_450_nodes_has_450_rows():
    # 450 (not 1000 as in C++): leaves room for about two Python frames per recursion level.
    r = levelOrder(build_chain(450))
    assert len(r) == 450, f"expected 450 rows, got {len(r)}"
    assert r[0] == [0]
    assert r[449] == [449]


def test_randomized_vs_depth_bucketing():
    for _ in range(200):
        t = random_tree(rand_int(0, 40), -20, 20)
        expected = []
        bucket(t, 0, expected)
        assert levelOrder(t) == expected
