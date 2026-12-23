from missing_number import missingNumber
from dsa_helpers import rand_int, rng


def test_examples():
    assert missingNumber([3, 0, 1]) == 2
    assert missingNumber([0, 1]) == 2
    assert missingNumber([1]) == 0


def test_n_1():
    assert missingNumber([0]) == 1
    assert missingNumber([1]) == 0


def test_missing_0():
    assert missingNumber([4, 2, 1, 3]) == 0


def test_missing_n():
    assert missingNumber([2, 0, 1, 3]) == 4


def test_sorted_input_missing_a_middle_value():
    assert missingNumber([0, 1, 2, 4, 5]) == 3


def test_reverse_order():
    assert missingNumber([5, 4, 3, 1, 0]) == 2


def test_randomized_vs_brute_force():
    for _ in range(300):
        n = rand_int(1, 60)
        allv = list(range(n + 1))
        rng().shuffle(allv)
        missing = allv.pop()  # after the shuffle, the last element is the one we drop
        # Brute force check of the setup itself: `missing` is the only value of 0..n not in the list.
        assert [v for v in range(n + 1) if v not in allv] == [missing]
        assert missingNumber(allv) == missing, f"nums={allv}"
