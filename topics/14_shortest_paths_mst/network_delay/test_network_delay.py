import pytest

from dsa_helpers import rand_int
from network_delay import networkDelayTime


# Brute force: Floyd-Warshall over all pairs, then the largest distance from k.
def brute(times, n, k):
    INF = 10**12
    d = [[INF] * (n + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        d[i][i] = 0
    for u, v, w in times:
        d[u][v] = min(d[u][v], w)
    for m in range(1, n + 1):
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                d[i][j] = min(d[i][j], d[i][m] + d[m][j])
    worst = max(d[k][v] for v in range(1, n + 1))
    return -1 if worst >= INF else worst


def check(times, n, k, expected):
    got = networkDelayTime(times, n, k)
    assert got == expected, f"networkDelayTime({times}, {n}, {k}) returned {got!r}, expected {expected}"


def test_examples():
    check([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2, 2)
    check([[1, 2, 1]], 2, 1, 1)
    check([[1, 2, 1]], 2, 2, -1)


def test_single_node():
    check([], 1, 1, 0)


@pytest.mark.parametrize(
    "times, n, k",
    [
        ([], 3, 1),
        ([[1, 2, 5], [3, 2, 1]], 3, 1),  # node 3 only has an outgoing link
        ([[1, 2, 1], [2, 1, 1], [3, 4, 1]], 4, 1),
    ],
    ids=["no links", "a node with only an outgoing link", "a separate component"],
)
def test_unreachable_nodes(times, n, k):
    check(times, n, k, -1)


@pytest.mark.parametrize(
    "times, n, k, expected",
    [
        # 1 -> 2 -> 3 costs 2 but 1 -> 3 costs 10; the faster route wins.
        ([[1, 2, 1], [2, 3, 1], [1, 3, 10]], 3, 1, 2),
        # Fewer hops is not faster: 1 -> 4 directly costs 9, the three-hop route costs 3.
        ([[1, 4, 9], [1, 2, 1], [2, 3, 1], [3, 4, 1]], 4, 1, 3),
        # The answer is the farthest node, not the sum.
        ([[1, 2, 4], [1, 3, 7], [1, 4, 2]], 4, 1, 7),
    ],
    ids=["faster route wins", "fewer hops is not faster", "farthest node, not the sum"],
)
def test_multiple_paths(times, n, k, expected):
    check(times, n, k, expected)


@pytest.mark.parametrize(
    "times, n, k, expected",
    [
        ([[1, 2, 0], [2, 3, 0]], 3, 1, 0),
        ([[1, 2, 9], [1, 2, 3], [1, 2, 6]], 2, 1, 3),
    ],
    ids=["zero-weight links", "parallel links"],
)
def test_zero_weight_links_and_parallel_links(times, n, k, expected):
    check(times, n, k, expected)


@pytest.mark.parametrize(
    "times, n, k, expected",
    [
        ([[1, 2, 1], [2, 3, 1]], 3, 3, -1),
        ([[1, 2, 1], [2, 3, 1], [3, 1, 1]], 3, 3, 2),
    ],
    ids=["no way back", "a cycle brings the signal around"],
)
def test_links_are_directed(times, n, k, expected):
    check(times, n, k, expected)


def test_randomized_vs_floyd_warshall():
    for _ in range(200):
        n = rand_int(1, 8)
        m = rand_int(0, 20)
        times = []
        for _ in range(m):
            if n == 1:
                break
            u, v = rand_int(1, n), rand_int(1, n)
            if u == v:
                continue
            times.append([u, v, rand_int(0, 9)])
        k = rand_int(1, n)
        check(times, n, k, brute(times, n, k))
