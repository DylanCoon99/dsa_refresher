from single_number import singleNumber
from dsa_helpers import rand_int, rng

INT_MIN = -(2**31)
INT_MAX = 2**31 - 1


def test_examples():
    assert singleNumber([2, 2, 1]) == 1
    assert singleNumber([4, 1, 2, 1, 2]) == 4
    assert singleNumber([-7]) == -7


def test_n_1():
    assert singleNumber([5]) == 5
    assert singleNumber([0]) == 0


def test_the_single_value_is_0():
    assert singleNumber([3, 0, 3]) == 0


def test_negatives():
    assert singleNumber([-1, -1, -2]) == -2
    assert singleNumber([-3, 4, -3]) == 4
    assert singleNumber([-5, -9, -5, -9, -100]) == -100


def test_int_min_as_the_single_number():
    assert singleNumber([INT_MIN]) == INT_MIN
    assert singleNumber([7, INT_MIN, 7]) == INT_MIN
    assert singleNumber([INT_MAX, INT_MIN, INT_MAX]) == INT_MIN


def test_int_max_as_the_single_number():
    assert singleNumber([INT_MIN, INT_MAX, INT_MIN]) == INT_MAX


def test_the_pair_is_split_far_apart():
    assert singleNumber([1, 2, 3, 4, 5, 1, 2, 3, 4]) == 5


def test_randomized_vs_brute_force():
    for trial in range(300):
        nums = []
        for _ in range(rand_int(0, 20)):
            v = rand_int(-30, 30)
            nums += [v, v]
        # Pair values are in [-30, 30]; the single value is outside it, so it really appears once.
        single = rand_int(100, 1000) * (1 if trial % 2 == 0 else -1)
        nums.append(single)
        rng().shuffle(nums)
        # Brute force: the only value whose count is 1.
        expected = next(v for v in nums if nums.count(v) == 1)
        assert singleNumber(nums) == expected, f"nums={nums}"
