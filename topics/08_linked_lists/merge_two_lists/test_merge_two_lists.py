from merge_two_lists import mergeTwoLists
from dsa_helpers import build_list, to_list, rand_int, rand_list


def merged(a, b):
    return to_list(mergeTwoLists(build_list(a), build_list(b)))


def test_examples():
    assert merged([1, 2, 4], [1, 3, 4]) == [1, 1, 2, 3, 4, 4]
    assert merged([], []) == []
    assert merged([], [0]) == [0]


def test_both_empty():
    assert mergeTwoLists(None, None) is None


def test_first_empty():
    assert merged([], [1, 2, 3]) == [1, 2, 3]


def test_second_empty():
    assert merged([1, 2, 3], []) == [1, 2, 3]


def test_all_values_equal():
    assert merged([5, 5], [5, 5, 5]) == [5, 5, 5, 5, 5]


def test_one_list_entirely_before_the_other():
    assert merged([1, 2], [3, 4]) == [1, 2, 3, 4]
    assert merged([3, 4], [1, 2]) == [1, 2, 3, 4]


def test_different_lengths_interleaved():
    assert merged([1, 10], [2, 3, 4, 11, 12]) == [1, 2, 3, 4, 10, 11, 12]


def test_extreme_values():
    assert merged([-(2**31), 0], [0, 2**31 - 1]) == [-(2**31), 0, 0, 2**31 - 1]


def test_randomized_vs_sorted():
    for _ in range(300):
        a = sorted(rand_list(rand_int(0, 15), -20, 20))
        b = sorted(rand_list(rand_int(0, 15), -20, 20))
        assert merged(a, b) == sorted(a + b), f"a={a}, b={b}"
