import pytest

from copy_random_list import copyRandomList
from dsa_helpers import build_random_list, to_random_spec, rand_int, assert_fast


def node_ids(head):
    out = []
    while head is not None:
        out.append(id(head))
        head = head.next
    return out


# Copies the list built from spec and checks every property of a correct deep copy.
def check_copy(spec):
    original = build_random_list(spec)
    original_ids = node_ids(original)

    copy = copyRandomList(original)
    if not spec:
        assert copy is None
        return
    assert copy is not None, "expected a copy, got None"
    # A -2 entry would mean a random pointer leads outside the copy (e.g. into the original).
    assert to_random_spec(copy) == spec
    # No copied node may be an original node.
    assert not set(node_ids(copy)) & set(original_ids), "the copy reuses original nodes"
    # The original is unchanged: same structure, values and random targets...
    assert to_random_spec(original) == spec
    # ...and its nodes are exactly the ones it started with.
    assert node_ids(original) == original_ids


def test_examples():
    check_copy([(7, -1), (13, 0), (11, 4), (10, 2), (1, 0)])
    check_copy([(1, 0)])
    check_copy([])


@pytest.mark.parametrize(
    "spec",
    [
        [(5, -1)],
        [(5, 0)],
        [(1, 0), (2, 1), (3, 2)],
        [(1, -1), (2, -1), (3, -1)],
        [(1, 2), (2, 0), (3, 1)],
        [(1, 3), (2, 3), (3, 3), (4, 3)],
        [(4, 1), (4, 0), (4, -1), (4, 2)],
        [(-(2**31), 1), (2**31 - 1, 0)],
    ],
    ids=[
        "single node, random null",
        "single node, random to itself",
        "every random points to itself",
        "every random is null",
        "randoms point forward and backward",
        "all randoms point to the same node",
        "duplicate values do not confuse the mapping",
        "extreme values",
    ],
)
def test_edge_cases(spec):
    check_copy(spec)


def test_empty_list():
    assert copyRandomList(None) is None


def test_copy_has_the_right_length_and_terminates():
    copy = copyRandomList(build_random_list([(1, -1), (2, 0)]))
    assert copy is not None, "expected a copy, got None"
    assert copy.next is not None, "the copy is too short"
    assert copy.next.next is None


def test_randomized_vs_brute_force():
    for _ in range(300):
        n = rand_int(0, 20)
        spec = [(rand_int(-20, 20), rand_int(-1, n - 1)) for _ in range(n)]
        check_copy(spec)


def test_large_input():
    # 10^5 nodes with random targets spread over the whole list: finding each target by walking
    # from the head is ~5*10^9 steps in total.
    n = 100_000
    spec = [(i, rand_int(-1, n - 1)) for i in range(n)]
    original = build_random_list(spec)
    with assert_fast(2.0):
        copy = copyRandomList(original)
    assert copy is not None, "expected a copy, got None"
    assert to_random_spec(copy) == spec
    assert copy is not original
