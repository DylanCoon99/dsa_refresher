import pytest

from linked_list_cycle import hasCycle
from dsa_helpers import build_list, build_list_with_cycle, rand_int, rand_list, assert_fast


def test_examples():
    assert hasCycle(build_list_with_cycle([3, 2, 0, -4], 1)) is True
    assert hasCycle(build_list_with_cycle([1, 2], 0)) is True
    assert hasCycle(build_list_with_cycle([1], -1)) is False


def test_empty_list():
    assert hasCycle(None) is False


def test_single_node_without_cycle():
    assert hasCycle(build_list([1])) is False


def test_single_node_pointing_to_itself():
    assert hasCycle(build_list_with_cycle([1], 0)) is True


@pytest.mark.parametrize(
    "vals, pos",
    [
        ([1, 2, 3, 4, 5], 0),  # cycle through the head
        ([1, 2, 3, 4, 5, 6], 3),  # cycle starting in the middle
        ([1, 2, 3, 4], 3),  # tail points to itself
    ],
    ids=["through the head", "starts in the middle", "tail points to itself"],
)
def test_cycles(vals, pos):
    assert hasCycle(build_list_with_cycle(vals, pos)) is True


@pytest.mark.parametrize("vals", [[1, 2], [1, 2, 3], [1, 2, 3, 4]], ids=["2", "3", "4"])
def test_no_cycle_even_and_odd_lengths(vals):
    assert hasCycle(build_list(vals)) is False


def test_equal_values_do_not_make_a_cycle():
    assert hasCycle(build_list([7, 7, 7, 7])) is False


def test_the_list_is_not_modified():
    head = build_list_with_cycle([1, 2, 3], 1)
    hasCycle(head)
    assert head.val == 1
    assert head.next.val == 2
    assert head.next.next.val == 3
    assert head.next.next.next is head.next


def test_randomized_vs_brute_force():
    for _ in range(300):
        vals = rand_list(rand_int(0, 20), 0, 5)
        pos = -1 if not vals else rand_int(-1, len(vals) - 1)
        head = build_list_with_cycle(vals, pos)
        # Brute force: a visited set of node identities.
        seen = set()
        expected = False
        p = head
        while p is not None:
            if id(p) in seen:
                expected = True
                break
            seen.add(id(p))
            p = p.next
        assert hasCycle(head) is expected, f"vals={vals}, pos={pos}"


def test_large_input():
    n = 1_000_000
    head = build_list([1] * n)
    tail = head
    while tail.next:
        tail = tail.next
    tail.next = head  # cycle through the head
    with assert_fast(2.0):
        with_cycle = hasCycle(head)
    assert with_cycle is True
    tail.next = None  # same nodes, no cycle
    with assert_fast(2.0):
        without_cycle = hasCycle(head)
    assert without_cycle is False
