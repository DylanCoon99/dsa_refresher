import pytest

from merge_k_lists import mergeKLists
from dsa_helpers import build_list, to_list, rand_int, rand_list, assert_fast


# Builds the lists, merges them, and compares with "concatenate everything and sort".
def check_merge(inputs):
    heads = [build_list(vals) for vals in inputs]
    expected = sorted(v for vals in inputs for v in vals)
    assert to_list(mergeKLists(heads)) == expected


def test_examples():
    check_merge([[1, 4, 5], [1, 3, 4], [2, 6]])
    assert mergeKLists([]) is None
    assert mergeKLists([None]) is None


def test_empty_list_of_lists():
    assert mergeKLists([]) is None


def test_list_of_nones():
    assert mergeKLists([None] * 5) is None


@pytest.mark.parametrize(
    "inputs",
    [
        [[1, 2, 3]],
        [[], [2, 5], []],
        [[3], [2], [1], [0]],
        [[5, 5], [5], [5, 5, 5]],
        [[1, 9], [2, 8], [3, 7]],
        [[1, 9], [2, 8], [3, 7], [4, 6]],
        [[1, 2, 3, 4, 5, 6, 7, 8], [4], [], [0, 9]],
        [[-(2**31), 2**31 - 1], [0]],
    ],
    ids=[
        "one list",
        "one list among empty ones",
        "single-node lists in reverse order",
        "all values equal across lists",
        "odd list count",
        "even list count",
        "lists of very different lengths",
        "extreme values",
    ],
)
def test_edge_cases(inputs):
    check_merge(inputs)


def test_randomized_vs_sort_all():
    for _ in range(300):
        k = rand_int(0, 8)
        inputs = [sorted(rand_list(rand_int(0, 6), -20, 20)) for _ in range(k)]
        check_merge(inputs)


def test_large_input():
    # 6,000 lists x 10 nodes. Merging lists one at a time into an accumulator is
    # ~N*k/2 node steps, far too slow.
    k = 6_000
    inputs = [sorted(rand_list(10, -1_000_000, 1_000_000)) for _ in range(k)]
    heads = [build_list(vals) for vals in inputs]
    expected = sorted(v for vals in inputs for v in vals)
    with assert_fast(2.0):
        merged = mergeKLists(heads)
    assert merged is not None, "expected the merged list, got None"
    assert to_list(merged) == expected
