from two_sum import twoSum
from dsa_helpers import rand_int, rand_list, assert_fast


# Several pairs may be valid, so check the contract rather than one exact answer.
def check_pair(nums, target):
    got = twoSum(nums, target)
    assert len(got) == 2, f"expected [i, j], got {got!r}"
    i, j = got
    assert 0 <= i, f"i={i} is negative"
    assert i < j, f"need i < j, got i={i}, j={j}"
    assert j < len(nums), f"j={j} is out of range for n={len(nums)}"
    assert nums[i] + nums[j] == target, f"nums[{i}] + nums[{j}] != {target}"


def test_examples():
    assert twoSum([2, 7, 11, 15], 9) == [0, 1]
    assert twoSum([3, 2, 4], 6) == [1, 2]
    assert twoSum([3, 3], 6) == [0, 1]


def test_edge_cases():
    check_pair([1, 2], 3)  # minimum size
    check_pair([-3, 4, 3, 90], 0)  # negatives and zero target
    check_pair([5, 6, 7, 1, 9], 10)  # pair at the end
    check_pair([4, 4, 1], 5)  # duplicates where only one copy is usable
    check_pair([-1_000_000_000, 7, 1_000_000_000], 0)  # extreme values


def test_randomized():
    for _ in range(300):
        nums = rand_list(rand_int(2, 40), -50, 50)
        i = rand_int(0, len(nums) - 2)
        j = rand_int(i + 1, len(nums) - 1)
        check_pair(nums, nums[i] + nums[j])


def test_large_input():
    # Evens 0, 2, 4, ... plus two odd values at the end: the only valid pair is the last two,
    # so an O(n^2) pair scan has to do ~2*10^10 checks.
    n = 200_000
    nums = [2 * k for k in range(n - 2)] + [500_000_001, 500_000_003]
    with assert_fast(2.0):
        got = twoSum(nums, 1_000_000_004)
    assert got == [n - 2, n - 1]
