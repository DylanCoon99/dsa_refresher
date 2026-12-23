import pytest

from serialize_tree import serialize, deserialize
from dsa_helpers import TreeNode, build_tree, to_level_order, build_chain, rand_int

INT_MIN = -(2**31)
INT_MAX = 2**31 - 1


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


def check_round_trip(t):
    # Round trip keeps shape and values; serialize is canonical and does not mutate the tree.
    before = to_level_order(t)
    s = serialize(t)
    assert isinstance(s, str), f"serialize must return a str, got {type(s).__name__}"
    assert to_level_order(t) == before, "serialize modified the tree"
    back = deserialize(s)
    assert to_level_order(back) == before, "deserialize(serialize(t)) differs from t"
    assert serialize(back) == s, "serialize(deserialize(s)) != s"


def test_examples():
    check_round_trip(build_tree([1, 2, 3, None, None, 4, 5]))
    assert deserialize(serialize(None)) is None
    assert serialize(build_tree([1, 2])) != serialize(build_tree([1, None, 2]))


def test_empty_tree():
    s = serialize(None)
    assert isinstance(s, str), f"serialize must return a str, got {type(s).__name__}"
    assert deserialize(s) is None
    assert serialize(deserialize(s)) == s


def test_single_node():
    check_round_trip(build_tree([0]))


def test_negative_values():
    check_round_trip(build_tree([-1, -2, -3, None, -4, -5, -6]))


def test_int_min_and_int_max():
    check_round_trip(build_tree([INT_MIN, INT_MAX, INT_MIN, None, INT_MAX]))
    t = deserialize(serialize(build_tree([INT_MIN])))
    assert t is not None, "expected a single node, got None"
    assert t.val == INT_MIN


def test_different_shapes_with_the_same_values_give_different_strings():
    assert serialize(build_tree([1, 2])) != serialize(build_tree([1, None, 2]))
    assert serialize(build_tree([1, 2, 3])) != serialize(build_tree([1, 2, None, 3]))
    assert serialize(build_tree([1])) != serialize(None)


def test_repeated_values():
    check_round_trip(build_tree([7, 7, 7, 7, None, 7, 7]))


def test_chains_of_450_nodes():
    # 450 nodes (not 1000 as in C++): leaves room for about two Python frames per recursion level.
    check_round_trip(build_chain(450))
    left = None
    for i in range(450):
        left = TreeNode(i, left, None)
    check_round_trip(left)


def test_deserialize_returns_independent_nodes():
    t = build_tree([1, 2, 3])
    back = deserialize(serialize(t))
    assert back is not None, "expected a tree, got None"
    assert back is not t
    back.val = 99
    assert t.val == 1


def test_randomized_round_trips():
    for _ in range(300):
        rng_ = 5 if rand_int(0, 1) else 1_000_000
        check_round_trip(random_tree(rand_int(0, 40), -rng_, rng_))
