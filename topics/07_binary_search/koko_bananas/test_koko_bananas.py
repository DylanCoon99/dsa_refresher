from koko_bananas import minEatingSpeed
from dsa_helpers import rand_int, rand_list, assert_fast


def hours_at(piles, k):
    return sum((p + k - 1) // k for p in piles)


# Try every speed from 1 upward; only usable for small piles.
def brute(piles, h):
    k = 1
    while hours_at(piles, k) > h:
        k += 1
    return k


def test_examples():
    assert minEatingSpeed([3, 6, 7, 11], 8) == 4
    assert minEatingSpeed([30, 11, 23, 4, 20], 5) == 30
    assert minEatingSpeed([30, 11, 23, 4, 20], 6) == 23


def test_h_equals_n_answer_is_the_largest_pile():
    assert minEatingSpeed([5], 1) == 5
    assert minEatingSpeed([2, 9, 4, 9, 1], 5) == 9


def test_huge_h_speed_1_is_enough():
    assert minEatingSpeed([1, 2, 3, 4], 1_000_000_000) == 1
    assert minEatingSpeed([1_000_000_000], 1_000_000_000) == 1


def test_single_pile():
    assert minEatingSpeed([10], 3) == 4  # ceil(10/4) = 3, ceil(10/3) = 4
    assert minEatingSpeed([10], 10) == 1


def test_huge_piles_near_1e9():
    big = 1_000_000_000
    assert minEatingSpeed([big, big, big], 3) == big
    assert minEatingSpeed([big, big, big], big) == 4
    assert minEatingSpeed([big] * 10_000, big) == 10_000


def test_answer_is_exactly_the_boundary():
    # 7 bananas, h = 4: speed 2 takes 4 hours, speed 1 takes 7.
    assert minEatingSpeed([7], 4) == 2
    assert minEatingSpeed([7], 3) == 3


def test_randomized_vs_brute_force():
    for _ in range(400):
        n = rand_int(1, 8)
        piles = rand_list(n, 1, 40)
        h = rand_int(n, 3 * n + 40)
        assert minEatingSpeed(piles, h) == brute(piles, h), f"piles={piles}, h={h}"


def test_large_input():
    # 10^4 piles of 10^9 and h = n + 1: any speed below 10^9 needs two hours per pile (2n > n + 1),
    # so the answer is 10^9. Trying speeds 1, 2, 3, ... costs ~10^9 * n operations.
    piles = [1_000_000_000] * 10_000
    with assert_fast(2.0):
        a = minEatingSpeed(piles, 10_001)
        # Same piles with h = 2n: speed 5*10^8 needs exactly two hours each.
        b = minEatingSpeed(piles, 20_000)
    assert a == 1_000_000_000
    assert b == 500_000_000
