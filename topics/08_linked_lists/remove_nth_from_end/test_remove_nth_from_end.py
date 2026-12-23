from remove_nth_from_end import removeNthFromEnd
from dsa_helpers import build_list, to_list, rand_int, rand_list


def removed(vals, n):
    return to_list(removeNthFromEnd(build_list(vals), n))


def test_examples():
    assert removed([1, 2, 3, 4, 5], 2) == [1, 2, 3, 5]
    assert removeNthFromEnd(build_list([1]), 1) is None
    assert removed([1, 2], 2) == [2]


def test_single_node_becomes_none():
    assert removeNthFromEnd(build_list([5]), 1) is None


def test_remove_the_head():
    assert removed([1, 2, 3], 3) == [2, 3]
    assert removed([1, 2, 3, 4, 5], 5) == [2, 3, 4, 5]


def test_remove_the_tail():
    assert removed([1, 2, 3], 1) == [1, 2]
    assert removed([1, 2], 1) == [1]


def test_remove_a_middle_node():
    assert removed([1, 2, 3, 4], 3) == [1, 3, 4]
    assert removed([1, 2, 3], 2) == [1, 3]


def test_duplicate_values_the_position_decides_not_the_value():
    assert removed([4, 4, 4, 9], 2) == [4, 4, 9]
    assert removed([9, 4, 4, 4], 4) == [4, 4, 4]


def test_the_returned_head_is_the_original_head_when_it_is_not_removed():
    head = build_list([1, 2, 3])
    assert removeNthFromEnd(head, 1) is head


def test_randomized_vs_brute_force():
    for _ in range(300):
        vals = rand_list(rand_int(1, 30), -50, 50)
        n = rand_int(1, len(vals))
        expected = vals[:]
        del expected[-n]
        assert removed(vals, n) == expected, f"vals={vals}, n={n}"
