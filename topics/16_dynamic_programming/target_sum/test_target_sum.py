import pytest

from dsa_helpers import rand_int, rand_list
from target_sum import findTargetSumWays


# Try every sign assignment (bit i set = '-').
def brute(v, target):
    n = len(v)
    count = 0
    for mask in range(1 << n):
        if sum(-v[i] if mask >> i & 1 else v[i] for i in range(n)) == target:
            count += 1
    return count


def test_examples():
    assert findTargetSumWays([1, 1, 1, 1, 1], 3) == 5
    assert findTargetSumWays([1], 1) == 1
    assert findTargetSumWays([0, 0, 1], 1) == 4


@pytest.mark.parametrize(
    "nums, target, expected",
    [
        ([0, 0, 1], 1, 4),
        ([0], 0, 2),
        ([0, 0, 0, 0], 0, 16),
        ([0] * 20, 0, 1 << 20),
        ([1, 2, 3], 7, 0),  # above the total
        ([1, 2, 4], 2, 0),  # wrong parity: total 7 is odd, target even
        ([2, 4], 3, 0),
        ([1], 2, 0),
        ([1], -1, 1),
        ([1, 1, 1, 1, 1], -3, 5),
        ([1, 2, 3], -6, 1),
        ([1, 2, 3], -7, 0),
        ([1, 2, 3], 6, 1),  # target equal to the full sum
        ([1, 1], 0, 2),
        ([1, 2, 3], 0, 2),
    ],
    ids=[
        "zeros double the count 1",
        "single zero",
        "four zeros",
        "twenty zeros",
        "target above the total",
        "wrong parity",
        "target 3 from evens",
        "target 2 from one",
        "negative target, single",
        "negative target, five ones",
        "negative target, full sum",
        "negative target below the total",
        "target equals the full sum",
        "target 0, two ones",
        "target 0, one two three",
    ],
)
def test_edge_cases(nums, target, expected):
    assert findTargetSumWays(nums, target) == expected


def test_randomized_vs_brute_force():
    for _ in range(400):
        v = rand_list(rand_int(1, 12), 0, 9)
        total = sum(v)
        target = rand_int(-total - 2, total + 2)
        assert findTargetSumWays(list(v), target) == brute(v, target), f"{v} target {target}"
