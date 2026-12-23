from search_rotated import search
from dsa_helpers import rand_int


def rotate_right(v, r):
    return v[len(v) - r:] + v[:len(v) - r]


def brute(v, target):
    return v.index(target) if target in v else -1


def test_examples():
    assert search([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert search([4, 5, 6, 7, 0, 1, 2], 3) == -1
    assert search([1], 0) == -1


def test_n1():
    assert search([1], 1) == 0
    assert search([1], 2) == -1


def test_n2_both_orders():
    assert search([1, 3], 3) == 1
    assert search([3, 1], 3) == 0
    assert search([3, 1], 1) == 1
    assert search([3, 1], 2) == -1


def test_every_rotation_of_0_to_9_against_every_target_in_minus1_to_10():
    base = list(range(10))
    for r in range(10):
        nums = rotate_right(base, r)
        for target in range(-1, 11):
            assert search(nums, target) == brute(nums, target), f"nums={nums}, target={target}"


def test_negative_values():
    assert search([-2, 0, 3, -9, -5], -9) == 3
    assert search([-2, 0, 3, -9, -5], -5) == 4
    assert search([-2, 0, 3, -9, -5], -2) == 0


def test_randomized_vs_brute_force():
    for _ in range(300):
        n = rand_int(1, 50)
        base = []
        v = rand_int(-60, 0)
        for _ in range(n):
            base.append(v)
            v += rand_int(1, 3)
        nums = rotate_right(base, rand_int(0, n - 1))
        target = rand_int(-65, v + 3)
        assert search(nums, target) == brute(nums, target), f"nums={nums}, target={target}"
