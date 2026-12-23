from subsets import subsets
from dsa_helpers import rng, rand_int


# The order inside a subset does not matter: sort each subset, then the outer list.
def normalized(rows):
    return sorted(sorted(r) for r in rows)


def has_duplicates(rows):
    n = normalized(rows)
    return len({tuple(r) for r in n}) != len(n)


def brute(nums):
    n = len(nums)
    return [[nums[i] for i in range(n) if mask >> i & 1] for mask in range(1 << n)]


def check_subsets(nums):
    got = subsets(list(nums))
    assert not has_duplicates(got), f"duplicate subset for {nums}"
    assert normalized(got) == normalized(brute(nums)), f"subsets({nums})"


def test_examples():
    assert normalized(subsets([1, 2, 3])) == [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
    assert normalized(subsets([0])) == [[], [0]]
    assert subsets([]) == [[]]


def test_n_equals_zero():
    assert subsets([]) == [[]]


def test_n_equals_one():
    assert normalized(subsets([5])) == [[], [5]]


def test_negatives():
    assert normalized(subsets([-3, -1, 2])) == [[], [-3], [-3, -1], [-3, -1, 2], [-3, 2], [-1], [-1, 2], [2]]


def test_n_equals_ten_gives_1024_distinct_subsets():
    nums = list(range(-5, 5))
    got = subsets(list(nums))
    assert len(got) == 1024
    assert not has_duplicates(got)
    check_subsets(nums)


def test_randomized_vs_brute_force():
    for _ in range(200):
        pool = list(range(-10, 11))
        rng().shuffle(pool)
        check_subsets(pool[:rand_int(0, 9)])
