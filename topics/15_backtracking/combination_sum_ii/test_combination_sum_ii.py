from itertools import combinations

from combination_sum_ii import combinationSum2
from dsa_helpers import rand_int, rand_list, assert_fast


# The order inside a combination does not matter: sort each, then the outer list.
def normalized(rows):
    return sorted(sorted(r) for r in rows)


def has_duplicates(rows):
    n = normalized(rows)
    return len({tuple(r) for r in n}) != len(n)


# Brute force: every subset of positions with the right sum, sorted, in a set.
def brute(cands, target):
    seen = set()
    for size in range(len(cands) + 1):
        for pos in combinations(range(len(cands)), size):
            if sum(cands[i] for i in pos) == target:
                seen.add(tuple(sorted(cands[i] for i in pos)))
    return sorted(list(s) for s in seen)


def test_examples():
    assert normalized(combinationSum2([10, 1, 2, 7, 6, 1, 5], 8)) == [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]
    assert normalized(combinationSum2([2, 5, 2, 1, 2], 5)) == [[1, 2, 2], [5]]
    assert normalized(combinationSum2([1, 1, 1, 1], 2)) == [[1, 1]]


def test_four_equal_values_target_two():
    assert combinationSum2([1, 1, 1, 1], 2) == [[1, 1]]


def test_no_solution():
    assert combinationSum2([2, 4, 6], 7) == []
    assert combinationSum2([1, 1], 3) == []


def test_candidate_used_only_once():
    # Reuse would reach the target, but each position may be used once.
    assert combinationSum2([3], 6) == []


def test_target_equals_one_candidate_duplicated():
    assert normalized(combinationSum2([4, 4, 2], 4)) == [[4]]


def test_no_duplicates_in_the_output():
    cands = [1, 1, 2, 2, 3, 3, 4]
    got = combinationSum2(list(cands), 6)
    assert not has_duplicates(got), f"duplicate combination in {got}"
    assert normalized(got) == brute(cands, 6)


def test_randomized_vs_brute_force():
    for _ in range(300):
        cands = rand_list(rand_int(1, 12), 1, 6)
        target = rand_int(1, 15)
        got = combinationSum2(list(cands), target)
        assert not has_duplicates(got), f"duplicate combination for {cands}, {target}"
        assert normalized(got) == brute(cands, target), f"combinationSum2({cands}, {target})"


def test_large_input():
    # 100 copies of 1, target 30: the only combination is thirty 1s. Without skipping equal values at a
    # level, the search generates C(100, 30) ~ 3*10^25 position-subsets.
    cands = [1] * 100
    with assert_fast(2.0):
        got = combinationSum2(cands, 30)
    assert len(got) == 1
    assert got[0] == [1] * 30
