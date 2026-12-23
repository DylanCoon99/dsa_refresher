import pytest

from last_stone_weight import lastStoneWeight
from dsa_helpers import rand_int, rand_list


# Obviously-correct simulation: sort every round and smash the two largest.
def brute(stones):
    stones = list(stones)
    while len(stones) > 1:
        stones.sort()
        y = stones.pop()
        x = stones.pop()
        if y != x:
            stones.append(y - x)
    return stones[0] if stones else 0


def test_examples():
    assert lastStoneWeight([2, 7, 4, 1, 8, 1]) == 1
    assert lastStoneWeight([5]) == 5
    assert lastStoneWeight([3, 3]) == 0


@pytest.mark.parametrize(
    "stones, expected",
    [
        ([1000], 1000),
        ([7, 7], 0),
        ([9, 4], 5),
        ([1, 1, 2, 2, 5, 5], 0),
        ([4, 4, 4], 4),
        ([10, 9, 1, 1], 1),
    ],
    ids=[
        "single stone",
        "two equal stones vanish",
        "two unequal stones",
        "everything cancels",
        "all equal, odd count",
        "difference becomes the heaviest again",
    ],
)
def test_edge_cases(stones, expected):
    assert lastStoneWeight(stones) == expected


def test_randomized_vs_brute_force():
    for _ in range(500):
        n = rand_int(1, 30)
        stones = rand_list(n, 1, rand_int(1, 1000))
        assert lastStoneWeight(list(stones)) == brute(stones), f"stones={stones!r}"
