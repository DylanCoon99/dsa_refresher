import pytest

from burst_balloons import maxCoins
from dsa_helpers import assert_fast, rand_int, rand_list


# Try every bursting order: choose which balloon of the remaining list bursts next and simulate it.
def brute(nums):
    if not nums:
        return 0
    best = 0
    for i in range(len(nums)):
        left = nums[i - 1] if i > 0 else 1
        right = nums[i + 1] if i + 1 < len(nums) else 1
        best = max(best, left * nums[i] * right + brute(nums[:i] + nums[i + 1 :]))
    return best


def test_examples():
    assert maxCoins([3, 1, 5, 8]) == 167
    assert maxCoins([1, 5]) == 10
    assert maxCoins([7]) == 7


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([7], 7),
        ([0], 0),
        ([0, 0, 0], 0),
        ([0, 5], 5),
        ([5, 0, 5], 30),
        ([2, 3], 9),
        ([1, 1, 1, 1], 4),  # every burst earns 1*1*1 = 1
        ([1] * 30, 30),
        ([1, 9, 1], 27),
    ],
    ids=[
        "single balloon",
        "single zero balloon",
        "three zeros",
        "zero then five",
        "zero between fives",
        "two balloons",
        "four ones",
        "thirty ones",
        "large value in the middle",
    ],
)
def test_edge_cases(nums, expected):
    assert maxCoins(nums) == expected


def test_randomized_vs_brute_force_over_all_orders():
    for _ in range(150):
        v = rand_list(rand_int(1, 7), 0, 9)
        assert maxCoins(list(v)) == brute(v), f"maxCoins({v})"


def test_large_input():
    # 100, then 298 zeros, then 100. Bursting a zero earns nothing and bursting an end 100 while a zero
    # still neighbours it also earns nothing, so burst the zeros first (0 coins), then the two 100s:
    # 1*100*100 = 10000 and 1*100*1 = 100.
    v = [0] * 300
    v[0] = v[-1] = 100
    with assert_fast(2.0):
        got = maxCoins(v)
    assert got == 10100
