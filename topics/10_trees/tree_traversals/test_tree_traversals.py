import pytest

from tree_traversals import preorderIterative, inorderIterative, postorderIterative, levelOrderFlat
from dsa_helpers import build_tree, to_level_order, build_chain, rand_int, assert_fast, TreeNode


def ref_pre(n, out):
    if n is None:
        return
    out.append(n.val)
    ref_pre(n.left, out)
    ref_pre(n.right, out)


def ref_in(n, out):
    if n is None:
        return
    ref_in(n.left, out)
    out.append(n.val)
    ref_in(n.right, out)


def ref_post(n, out):
    if n is None:
        return
    ref_post(n.left, out)
    ref_post(n.right, out)
    out.append(n.val)


def ref_level(root):
    out = []
    q = [root] if root else []
    for n in q:  # the list grows while we iterate: a simple queue
        out.append(n.val)
        if n.left:
            q.append(n.left)
        if n.right:
            q.append(n.right)
    return out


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


def check_all(t, pre, ino, post, level):
    assert preorderIterative(t) == pre, "preorder"
    assert inorderIterative(t) == ino, "inorder"
    assert postorderIterative(t) == post, "postorder"
    assert levelOrderFlat(t) == level, "level order"


def test_examples():
    t = build_tree([3, 9, 20, None, None, 15, 7])
    check_all(t, [3, 9, 20, 15, 7], [9, 3, 15, 20, 7], [9, 15, 7, 20, 3], [3, 9, 20, 15, 7])
    chain = build_tree([1, None, 2, None, 3])
    check_all(chain, [1, 2, 3], [1, 2, 3], [3, 2, 1], [1, 2, 3])


@pytest.mark.parametrize(
    "spec, pre, ino, post, level",
    [
        ([], [], [], [], []),
        ([-5], [-5], [-5], [-5], [-5]),
        ([1, 2, None, 3, None, 4], [1, 2, 3, 4], [4, 3, 2, 1], [4, 3, 2, 1], [1, 2, 3, 4]),
    ],
    ids=["empty tree", "single node", "left-only chain"],
)
def test_edge_cases(spec, pre, ino, post, level):
    check_all(build_tree(spec), pre, ino, post, level)


def test_traversals_do_not_modify_the_tree():
    spec = [1, 2, 3, 4, 5, None, 6]
    t = build_tree(spec)
    preorderIterative(t)
    inorderIterative(t)
    postorderIterative(t)
    levelOrderFlat(t)
    assert to_level_order(t) == spec


def test_randomized_vs_recursive_reference():
    for _ in range(200):
        t = random_tree(rand_int(0, 25), -20, 20)
        pre, ino, post = [], [], []
        ref_pre(t, pre)
        ref_in(t, ino)
        ref_post(t, post)
        check_all(t, pre, ino, post, ref_level(t))


N = 100_000


@pytest.mark.parametrize(
    "fn, descending",
    [
        (preorderIterative, False),
        (inorderIterative, False),
        (postorderIterative, True),
        (levelOrderFlat, False),
    ],
    ids=["preorder", "inorder", "postorder", "level order"],
)
def test_large_chain(fn, descending):
    # Right-leaning chain with values 0..n-1, 10^5 deep. A recursive traversal needs one Python
    # frame per node and raises RecursionError (the default limit is about 1000).
    t = build_chain(N)
    expected = list(range(N - 1, -1, -1)) if descending else list(range(N))
    with assert_fast(2.0):
        got = fn(t)
    ok = got == expected  # (not asserted inline: a failure would try to print 10^5 numbers)
    assert ok, f"{fn.__name__} on a {N}-node chain returned the wrong sequence (length {len(got)})"
