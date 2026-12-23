import pytest

from dsa_helpers import assert_fast, rand_int, rand_list
from jump_game_ii import jump


# dp[j] = fewest jumps to reach j, or -1; O(n * max) and obviously correct.
def brute(nums):
    n = len(nums)
    dp = [-1] * n
    dp[0] = 0
    for i in range(n):
        if dp[i] < 0:
            continue
        for j in range(i + 1, min(i + nums[i], n - 1) + 1):
            if dp[j] < 0 or dp[i] + 1 < dp[j]:
                dp[j] = dp[i] + 1
    return dp[n - 1]


def test_examples():
    assert jump([2, 3, 1, 1, 4]) == 2
    assert jump([2, 3, 0, 1, 4]) == 2
    assert jump([5]) == 0


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([0], 0),
        ([9], 0),
        ([1, 0], 1),  # reaches the end in one jump
        ([4, 1, 1, 1, 1], 1),
        ([10, 0, 0], 1),
        ([1, 1, 1, 1, 1], 4),  # all ones need n - 1 jumps
        # From 0 you can land on index 1 (value 1) or index 2 (value 10): index 2 is the better launch.
        ([2, 1, 10, 0, 0, 0, 0, 0, 0, 0, 0], 2),
        # 0 -> 1 (value 4) reaches index 5, the end.
        ([3, 4, 1, 1, 1, 1], 2),
        ([4, 0, 0, 0, 5, 0], 2),  # zeros that are never landed on
    ],
    ids=[
        "single element zero",
        "single element positive",
        "one jump, two elements",
        "one jump, exact",
        "one jump, overshoot",
        "all ones",
        "a later index is the better launch",
        "a mid-range jump is the right one",
        "zeros never landed on",
    ],
)
def test_edge_cases(nums, expected):
    assert jump(nums) == expected


def test_randomized_vs_brute_force():
    checked = 0
    for trial in range(1500):
        if checked >= 300:
            break
        v = rand_list(rand_int(1, 12), 0, 4)
        expected = brute(v)
        if expected < 0:
            continue  # the contract only covers reachable inputs
        checked += 1
        assert jump(v) == expected, f"trial {trial}: nums={v}"
    assert checked >= 200


def test_large_input():
    # Every index can jump 10^4: each jump covers exactly 10^4 more indices, so the last index
    # (distance 99999) needs ceil(99999 / 10^4) = 10 jumps.
    nums = [10_000] * 100_000
    with assert_fast(2.0):
        got = jump(nums)
    assert got == 10
