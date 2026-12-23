import pytest

from sort_colors import sortColors
from dsa_helpers import rand_int, rand_list


def check_sorted(nums):
    expected = sorted(nums)
    got = list(nums)
    sortColors(got)
    assert got == expected, f"input {nums}: expected {expected}, got {got}"


def test_examples():
    a = [2, 0, 2, 1, 1, 0]
    sortColors(a)
    assert a == [0, 0, 1, 1, 2, 2]
    b = [2, 0, 1]
    sortColors(b)
    assert b == [0, 1, 2]
    c = [1]
    sortColors(c)
    assert c == [1]


@pytest.mark.parametrize(
    "nums",
    [
        [0],
        [2],
        [0, 0, 0, 0],
        [1, 1, 1],
        [2, 2, 2, 2, 2],
        [2, 0, 2, 0],
        [1, 0, 1, 0],
        [2, 1, 2, 1],
        [0, 0, 1, 1, 2, 2],
        [2, 2, 1, 1, 0, 0],
        [2, 0, 0, 1, 2, 0, 1],
    ],
    ids=[
        "length 1: 0",
        "length 1: 2",
        "all 0",
        "all 1",
        "all 2",
        "only 0 and 2",
        "only 0 and 1",
        "only 1 and 2",
        "already sorted",
        "reversed",
        "a 2 swapped to the back brings a 0 forward",
    ],
)
def test_edge_cases(nums):
    check_sorted(nums)


def test_randomized_vs_sort():
    for _ in range(300):
        check_sorted(rand_list(rand_int(1, 30), 0, 2))
