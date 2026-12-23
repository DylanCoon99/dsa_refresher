import pytest

from dsa_helpers import assert_fast, rand_int, rand_list
from jump_game import canJump


# Mark every index reachable from 0 by trying all jump lengths: obviously correct, O(n * max).
def brute(nums):
    n = len(nums)
    ok = [False] * n
    ok[0] = True
    for i in range(n):
        if not ok[i]:
            continue
        for j in range(i, min(i + nums[i], n - 1) + 1):
            ok[j] = True
    return ok[n - 1]


def test_examples():
    assert canJump([2, 3, 1, 1, 4]) is True
    assert canJump([3, 2, 1, 0, 4]) is False
    assert canJump([0]) is True


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([0], True),
        ([7], True),
        ([0, 1], False),  # zero at the start with n > 1
        ([0, 5, 5, 5], False),
        ([2, 0, 1], True),  # a zero you can jump over
        ([3, 0, 0, 1], True),
        ([1, 3, 0, 0, 1], True),
        ([1, 1, 0, 1], False),  # a zero you cannot jump over
        ([2, 0, 0, 1], False),
        ([1, 1, 0], True),  # a zero on the last index is fine
        ([4, 0, 0, 0, 0], True),  # exact jump to the end
        ([100, 0], True),  # a long jump overshoots the end
        ([4, 1, 0, 0, 0, 1], False),  # a big jump early does not fix a later gap
    ],
    ids=[
        "single element zero",
        "single element positive",
        "zero at the start",
        "zero at the start, long list",
        "jumpable zero",
        "jumpable zeros",
        "jumpable zeros after a big jump",
        "unjumpable zero",
        "unjumpable zeros",
        "zero on the last index",
        "exact jump to the end",
        "jump overshoots the end",
        "big early jump, later gap",
    ],
)
def test_edge_cases(nums, expected):
    assert canJump(nums) is expected


def test_randomized_vs_brute_force():
    for trial in range(400):
        v = rand_list(rand_int(1, 12), 0, 3)
        assert canJump(v) is brute(v), f"trial {trial}: nums={v}"


def test_large_input():
    n = 100_000
    # Every index can jump 10^4 ahead: the end is reachable.
    reachable = [10_000] * n
    # Same, but indices [50000, 60000) are zeros. Index 49999 reaches at most 59999 (a zero), and
    # nothing before it reaches further, so the end is unreachable.
    blocked = [10_000] * n
    for i in range(50_000, 60_000):
        blocked[i] = 0
    with assert_fast(2.0):
        a = canJump(reachable)
    assert a is True
    with assert_fast(2.0):
        b = canJump(blocked)
    assert b is False
