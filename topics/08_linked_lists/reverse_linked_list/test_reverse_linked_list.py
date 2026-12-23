from reverse_linked_list import reverseList
from dsa_helpers import build_list, to_list, rand_int, rand_list, assert_fast


def test_examples():
    assert to_list(reverseList(build_list([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(reverseList(build_list([1, 2]))) == [2, 1]
    assert reverseList(None) is None


def test_one_node():
    r = reverseList(build_list([7]))
    assert r is not None, "expected the single node back, got None"
    assert r.val == 7
    assert r.next is None


def test_two_nodes():
    r = reverseList(build_list([1, 2]))
    assert r is not None, "expected 2 -> 1, got None"
    assert r.val == 2
    assert r.next is not None, "expected 2 -> 1, got a one-node list"
    assert r.next.val == 1
    assert r.next.next is None  # the old head must not keep pointing at the old tail


def test_duplicates_and_extreme_values():
    vals = [4, 4, -(2**31), 2**31 - 1, 4]
    assert to_list(reverseList(build_list(vals))) == vals[::-1]


def test_randomized_vs_brute_force():
    for _ in range(300):
        vals = rand_list(rand_int(0, 30), -50, 50)
        assert to_list(reverseList(build_list(vals))) == vals[::-1]


def test_large_input():
    # 10^6 nodes: a recursive reversal raises RecursionError (Python's default limit is 1000).
    n = 1_000_000
    vals = list(range(n))
    head = build_list(vals)
    with assert_fast(2.0):
        r = reverseList(head)
    assert r is not None, "expected the reversed list, got None"
    assert r.val == n - 1
    assert to_list(r) == vals[::-1]
