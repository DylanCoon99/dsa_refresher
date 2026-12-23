import pytest

from dedup_sorted import removeDuplicates
from dsa_helpers import rand_int, rand_list


# Only the first k entries are part of the contract.
def check_dedup(nums):
    nums = list(nums)
    expected = []
    for x in nums:
        if not expected or expected[-1] != x:
            expected.append(x)
    k = removeDuplicates(nums)
    assert k == len(expected), f"expected k={len(expected)}, got {k}"
    assert len(nums) >= len(expected), "the list must not be shortened below k"
    assert nums[:k] == expected, f"first {k} entries are {nums[:k]}, expected {expected}"


def test_examples():
    a = [1, 1, 2]
    assert removeDuplicates(a) == 2
    assert a[:2] == [1, 2]

    b = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    assert removeDuplicates(b) == 5
    assert b[:5] == [0, 1, 2, 3, 4]

    c = []
    assert removeDuplicates(c) == 0


@pytest.mark.parametrize(
    "nums",
    [
        [],
        [7],
        [5, 5, 5, 5, 5],
        [-3, -1, 0, 2, 9],
        [-4, -4, -2, -2, -2, 0, 0],
        [1, 1],
        [1, 2, 3, 3, 3],
    ],
    ids=[
        "empty",
        "single element",
        "all equal",
        "already unique",
        "negatives with duplicates",
        "two elements, equal",
        "duplicates only at the end",
    ],
)
def test_edge_cases(nums):
    check_dedup(nums)


def test_randomized():
    for _ in range(300):
        nums = sorted(rand_list(rand_int(0, 40), -10, 10))
        check_dedup(nums)
