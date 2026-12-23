from combination_sum import combinationSum
from dsa_helpers import rng, rand_int


# The order inside a combination does not matter: sort each, then the outer list.
def normalized(rows):
    return sorted(sorted(r) for r in rows)


def has_duplicates(rows):
    n = normalized(rows)
    return len({tuple(r) for r in n}) != len(n)


# Brute force by DP over sums: ways[t] = every sorted multiset summing to t, built by adding
# one candidate to a multiset for t - c and re-sorting; a set collapses repeats.
def brute(candidates, target):
    ways = [set() for _ in range(target + 1)]
    ways[0].add(())
    for t in range(1, target + 1):
        for c in candidates:
            if c <= t:
                for combo in ways[t - c]:
                    ways[t].add(tuple(sorted(combo + (c,))))
    return sorted(list(w) for w in ways[target])


def check_sum(candidates, target):
    got = combinationSum(list(candidates), target)
    assert not has_duplicates(got), f"duplicate combination in {got}"
    assert normalized(got) == brute(candidates, target)


def test_examples():
    assert normalized(combinationSum([2, 3, 6, 7], 7)) == [[2, 2, 3], [7]]
    assert normalized(combinationSum([2, 3, 5], 8)) == [[2, 2, 2, 2], [2, 3, 3], [3, 5]]
    assert combinationSum([5, 6], 3) == []


def test_target_smaller_than_every_candidate():
    assert combinationSum([4, 7, 9], 3) == []


def test_target_equal_to_a_candidate():
    assert normalized(combinationSum([7, 11], 7)) == [[7]]


def test_no_combination_reaches_the_target():
    assert combinationSum([4, 6], 9) == []


def test_only_candidate_one():
    assert combinationSum([1], 10) == [[1] * 10]


def test_candidate_one_with_others_target_ten():
    cands = [1, 2, 3, 4, 5]
    got = combinationSum(cands, 10)
    assert len(got) == 30  # partitions of 10 into parts of size at most 5
    assert not has_duplicates(got)
    assert normalized(got) == brute(cands, 10)


def test_unsorted_candidates():
    check_sum([7, 2, 5, 3], 12)


def test_randomized_vs_brute_force():
    for _ in range(300):
        pool = list(range(1, 13))
        rng().shuffle(pool)
        pool = pool[:rand_int(1, 5)]
        check_sum(pool, rand_int(1, 30))
