import pytest

from max_path_sum import maxPathSum
from dsa_helpers import TreeNode, build_tree, build_chain, rand_int


def brute(root):
    # Reference: try every pair of nodes (including a node with itself), summing the path between them.
    nodes, par, dep = [], {}, {}
    stack = [(root, None, 0)]
    while stack:
        n, p, d = stack.pop()
        nodes.append(n)
        par[n] = p
        dep[n] = d
        for c in (n.left, n.right):
            if c is not None:
                stack.append((c, n, d + 1))
    best = None
    for u in nodes:
        for v in nodes:
            a, b = u, v
            total = 0
            while a is not b:  # climb the deeper one until they meet at the LCA
                if dep[a] >= dep[b]:
                    total += a.val
                    a = par[a]
                else:
                    total += b.val
                    b = par[b]
            total += a.val  # the LCA itself, counted once
            if best is None or total > best:
                best = total
    return best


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


def test_examples():
    assert maxPathSum(build_tree([1, 2, 3])) == 6
    assert maxPathSum(build_tree([-10, 9, 20, None, None, 15, 7])) == 42
    assert maxPathSum(build_tree([-3])) == -3


def test_single_node():
    assert maxPathSum(build_tree([5])) == 5
    assert maxPathSum(build_tree([-1000])) == -1000


def test_all_negative_answer_is_the_largest_single_node():
    assert maxPathSum(build_tree([-2, -1])) == -1
    assert maxPathSum(build_tree([-5, -3, -8, -9, -2, -7, -4])) == -2
    assert maxPathSum(build_tree([-4, -9, -1, None, -3])) == -1


def test_best_path_does_not_pass_through_the_root():
    # 5 -> 10 -> 6 = 21 below a very negative root and a negative right child.
    assert maxPathSum(build_tree([-20, 10, -30, 5, 6])) == 21
    assert maxPathSum(build_tree([-10, 9, 20, None, None, 15, 7])) == 42


def test_path_may_use_only_one_arm_below_a_node():
    # Root 1 with arms 10 (left) and 2 (right, negative child below): best is 10 + 1 + 2 = 13.
    assert maxPathSum(build_tree([1, 10, 2, None, None, -50])) == 13
    # Taking a second arm would hurt: 4 -> 3 only.
    assert maxPathSum(build_tree([3, 4, -100])) == 7


def test_negative_node_in_the_middle_is_skipped_when_possible():
    assert maxPathSum(build_tree([2, -1, -2])) == 2
    assert maxPathSum(build_tree([-1, 5, None, 4])) == 9  # 4 -> 5 without the root


def test_skewed_tree_of_450_nodes():
    # 450 nodes (not 1000 as in C++): leaves room for about two Python frames per recursion level.
    assert maxPathSum(build_chain(450)) == 101025  # 0 + 1 + ... + 449


@pytest.mark.parametrize("lo, hi", [(-10, 10), (-10, 2)], ids=["mixed values", "mostly negative values"])
def test_randomized_vs_all_node_pairs(lo, hi):
    for _ in range(300 if hi == 10 else 100):
        t = random_tree(rand_int(1, 14), lo, hi)
        assert maxPathSum(t) == brute(t)
