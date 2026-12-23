import pytest

from cheapest_flights_k_stops import findCheapestPrice
from dsa_helpers import rand_int


# Brute force: depth-first search over every route of at most k + 1 flights (cities may repeat).
def brute(flights, src, dst, k):
    best = [10**9]

    def dfs(at, flights_left, cost):
        if at == dst:
            best[0] = min(best[0], cost)
        if flights_left == 0:
            return
        for f, t, price in flights:
            if f == at:
                dfs(t, flights_left - 1, cost + price)

    dfs(src, k + 1, 0)
    return -1 if best[0] == 10**9 else best[0]


def check(n, flights, src, dst, k, expected):
    got = findCheapestPrice(n, flights, src, dst, k)
    assert got == expected, f"findCheapestPrice({n}, {flights}, {src}, {dst}, {k}) returned {got!r}, expected {expected}"


def test_examples():
    a = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]
    check(4, a, 0, 3, 1, 700)
    b = [[0, 1, 100], [1, 2, 100], [0, 2, 500]]
    check(3, b, 0, 2, 1, 200)
    check(3, b, 0, 2, 0, 500)


# 0 -> 1 -> 2 -> 3 -> 4 costs 4 (3 stops); the direct flight costs 100.
CHAIN = [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [0, 4, 100]]
# A middle option: 0 -> 2 -> 4 costs 20 with one stop.
MIDDLE = [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [0, 2, 10], [2, 4, 10], [0, 4, 100]]


@pytest.mark.parametrize(
    "flights, k, expected",
    [
        (CHAIN, 0, 100),
        (CHAIN, 1, 100),
        (CHAIN, 2, 100),
        (CHAIN, 3, 4),
        (CHAIN, 4, 4),
        (MIDDLE, 1, 20),
        (MIDDLE, 2, 12),  # 0 -> 1 -> 2 -> 4
        (MIDDLE, 3, 4),
    ],
    ids=["chain k=0", "chain k=1", "chain k=2", "chain k=3", "chain k=4", "middle k=1", "middle k=2", "middle k=3"],
)
def test_the_cheapest_path_has_too_many_stops(flights, k, expected):
    check(5, flights, 0, 4, k, expected)


@pytest.mark.parametrize(
    "n, flights, dst, expected",
    [
        (3, [[0, 1, 5], [1, 2, 5], [0, 2, 50]], 2, 50),
        (3, [[0, 1, 5], [1, 2, 5], [0, 2, 50]], 1, 5),
        (3, [[0, 1, 5], [1, 2, 5]], 2, -1),
    ],
    ids=["direct flight beats two hops", "direct flight to a nearer city", "no direct flight"],
)
def test_k_zero_allows_only_a_direct_flight(n, flights, dst, expected):
    check(n, flights, 0, dst, 0, expected)


@pytest.mark.parametrize(
    "n, flights, dst, k",
    [
        (3, [], 2, 2),
        (3, [[2, 0, 1], [1, 2, 1]], 2, 2),  # flights point the wrong way
        (4, [[0, 1, 1], [2, 3, 1]], 3, 3),
    ],
    ids=["no flights", "flights point the wrong way", "destination in another component"],
)
def test_unreachable(n, flights, dst, k):
    check(n, flights, 0, dst, k, -1)


def test_stop_limit_trap():
    # Dijkstra on price alone settles city 2 through 0 -> 1 -> 2 (cost 2, already one stop used),
    # then extends to city 3 using a second stop. With k = 1 the valid answer is 0 -> 2 -> 3.
    f = [[0, 1, 1], [1, 2, 1], [0, 2, 5], [2, 3, 1]]
    check(4, f, 0, 3, 1, 6)
    check(4, f, 0, 3, 2, 3)
    check(4, f, 0, 3, 0, -1)


def test_cycles_do_not_help():
    check(3, [[0, 1, 1], [1, 0, 1], [1, 2, 1]], 0, 2, 5, 2)


def test_randomized_vs_enumeration():
    for _ in range(200):
        n = rand_int(2, 6)
        flights = []
        for u in range(n):
            for v in range(n):
                if u != v and rand_int(0, 2) == 0:
                    flights.append([u, v, rand_int(1, 20)])
        src, dst = rand_int(0, n - 1), rand_int(0, n - 1)
        if src == dst:
            dst = (src + 1) % n
        k = rand_int(0, n - 1)
        check(n, flights, src, dst, k, brute(flights, src, dst, k))
