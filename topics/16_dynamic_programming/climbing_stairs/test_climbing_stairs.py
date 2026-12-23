import pytest

from climbing_stairs import climbStairs


# Plain recursion over the last move: obviously correct, exponential, fine for small n.
def brute(n):
    if n < 0:
        return 0
    if n == 0:
        return 1
    return brute(n - 1) + brute(n - 2)


def test_examples():
    assert climbStairs(2) == 2
    assert climbStairs(3) == 3
    assert climbStairs(4) == 5


@pytest.mark.parametrize(
    "n, expected",
    [(1, 1), (2, 2), (10, 89), (44, 1134903170), (45, 1836311903)],
    ids=["n=1", "n=2", "n=10", "n=44", "n=45"],
)
def test_edge_cases(n, expected):
    assert climbStairs(n) == expected


def test_every_n_up_to_25_vs_brute_force():
    for n in range(1, 26):
        assert climbStairs(n) == brute(n), f"climbStairs({n})"
