from reorder_list import reorderList
from dsa_helpers import build_list, to_list, rand_int, rand_list


# Brute-force expected order of indices: 0, n-1, 1, n-2, ...
def expected_order(n):
    order = []
    lo, hi = 0, n - 1
    while lo <= hi:
        order.append(lo)
        lo += 1
        if lo <= hi:
            order.append(hi)
            hi -= 1
    return order


# Builds a list, reorders it, then checks values AND node identity (same nodes, new order).
def check_reorder(vals):
    n = len(vals)
    head = build_list(vals)
    original = []
    p = head
    while p is not None:
        original.append(p)
        p = p.next
    assert len(original) == n

    reorderList(head)

    # Walk at most n + 1 steps so a cyclic result fails instead of hanging.
    after = []
    p = head
    while p is not None and len(after) <= n:
        after.append(p)
        p = p.next
    assert len(after) == n, f"expected {n} nodes after reordering, walked {len(after)}"
    assert p is None, "the last node's next must be None"
    for i, j in enumerate(expected_order(n)):
        assert after[i] is original[j], f"position {i}: expected the node originally at index {j}"
        assert after[i].val == vals[j]


def test_examples():
    a = build_list([1, 2, 3, 4])
    reorderList(a)
    assert to_list(a) == [1, 4, 2, 3]
    b = build_list([1, 2, 3, 4, 5])
    reorderList(b)
    assert to_list(b) == [1, 5, 2, 4, 3]


def test_none_does_not_crash():
    assert reorderList(None) is None


def test_single_node():
    h = build_list([9])
    reorderList(h)
    assert to_list(h) == [9]


def test_two_nodes_unchanged():
    h = build_list([1, 2])
    reorderList(h)
    assert to_list(h) == [1, 2]


def test_lengths_0_to_6_exhaustively_with_node_identity():
    for n in range(7):
        check_reorder(list(range(1, n + 1)))


def test_duplicate_values_still_reuse_the_right_nodes():
    check_reorder([7, 7, 7, 7, 7])


def test_randomized_vs_brute_force():
    for _ in range(300):
        check_reorder(rand_list(rand_int(0, 50), -100, 100))
