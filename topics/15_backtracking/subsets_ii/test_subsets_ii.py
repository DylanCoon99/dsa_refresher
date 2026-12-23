from subsets_ii import subsetsWithDup
from dsa_helpers import rand_int, rand_list


# The order inside a subset does not matter: sort each subset, then the outer list.
def normalized(rows):
    return sorted(sorted(r) for r in rows)


def has_duplicates(rows):
    n = normalized(rows)
    return len({tuple(r) for r in n}) != len(n)


# Every bitmask, each subset sorted, collected in a set so repeats collapse.
def brute(nums):
    n = len(nums)
    seen = {tuple(sorted(nums[i] for i in range(n) if mask >> i & 1)) for mask in range(1 << n)}
    return sorted(list(s) for s in seen)


def check_subsets(nums):
    got = subsetsWithDup(list(nums))
    assert not has_duplicates(got), f"duplicate subset for {nums}"
    assert normalized(got) == brute(nums), f"subsetsWithDup({nums})"


def test_examples():
    assert normalized(subsetsWithDup([1, 2, 2])) == [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]
    assert normalized(subsetsWithDup([2, 2, 2])) == [[], [2], [2, 2], [2, 2, 2]]
    assert normalized(subsetsWithDup([0])) == [[], [0]]


def test_empty():
    assert subsetsWithDup([]) == [[]]


def test_all_equal():
    got = subsetsWithDup([2, 2, 2])
    assert len(got) == 4
    assert not has_duplicates(got)


def test_a_mix_unsorted_input():
    # 4,1,4,1,-2: counts 4 x2, 1 x2, -2 x1 -> 3 * 3 * 2 = 18 distinct subsets
    nums = [4, 1, 4, 1, -2]
    got = subsetsWithDup(list(nums))
    assert len(got) == 18
    assert not has_duplicates(got)
    assert normalized(got) == brute(nums)


def test_no_duplicates_in_the_output():
    got = subsetsWithDup([1, 1, 2, 2, 3, 3])
    assert len(got) == 27  # 3 * 3 * 3
    assert not has_duplicates(got)


def test_all_distinct():
    check_subsets([3, -1, 2, 7])


def test_randomized_vs_brute_force():
    for _ in range(300):
        check_subsets(rand_list(rand_int(0, 10), -3, 3))
