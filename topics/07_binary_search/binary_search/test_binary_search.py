import pytest

from binary_search import search
from dsa_helpers import rand_int, assert_fast

INT_MIN = -(2**31)
INT_MAX = 2**31 - 1


def test_examples():
    assert search([-1, 0, 3, 5, 9, 12], 9) == 4
    assert search([-1, 0, 3, 5, 9, 12], 2) == -1
    assert search([5], 5) == 0


def test_n1_hit():
    assert search([7], 7) == 0


def test_n1_miss():
    assert search([7], 6) == -1
    assert search([7], 8) == -1


def test_target_at_both_ends():
    a = [1, 4, 6, 9, 11, 20, 30]
    assert search(a, 1) == 0
    assert search(a, 30) == 6


def test_targets_outside_the_range():
    a = [1, 4, 6, 9]
    assert search(a, 0) == -1
    assert search(a, 10) == -1


def test_int_min_and_int_max():
    a = [INT_MIN, -1, 0, INT_MAX]
    assert search(a, INT_MIN) == 0
    assert search(a, INT_MAX) == 3
    assert search(a, INT_MIN + 1) == -1
    assert search(a, INT_MAX - 1) == -1


@pytest.mark.parametrize("n", range(1, 13))
def test_every_index_of_small_arrays(n):
    a = [2 * i for i in range(n)]
    for i in range(n):
        assert search(a, 2 * i) == i, f"a={a}, target={2 * i}"
    for i in range(-1, n + 1):
        assert search(a, 2 * i + 1) == -1, f"a={a}, target={2 * i + 1}"


def test_randomized_vs_brute_force():
    for _ in range(300):
        a = []
        v = rand_int(-30, 0)
        for _ in range(rand_int(1, 25)):
            a.append(v)
            v += rand_int(1, 4)
        target = rand_int(-35, 100)
        expected = a.index(target) if target in a else -1
        assert search(a, target) == expected, f"a={a}, target={target}"


def test_large_input():
    # nums[i] = 2i + 1 (all odd), queried with q in [0, 2n): odd q hits at index (q-1)/2, even q misses.
    # 50_000 queries, so a linear scan per query is ~2.5*10^10 comparisons in total.
    n = 1_000_000
    nums = [2 * i + 1 for i in range(n)]
    queries = [(k * 7919 + 13) % (2 * n) for k in range(50_000)]
    expected = [(q - 1) // 2 if q % 2 == 1 else -1 for q in queries]
    assert sum(e >= 0 for e in expected) > 20_000
    with assert_fast(2.0):
        got = [search(nums, q) for q in queries]
    assert got == expected
