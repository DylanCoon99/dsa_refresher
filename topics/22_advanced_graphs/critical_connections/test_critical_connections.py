import pytest

from critical_connections import criticalConnections
from dsa_helpers import rand_int, rng, assert_fast


# Orient each pair as [min, max], then sort the list, so any valid answer compares equal.
def normalize(conns):
    out = []
    for e in conns:
        assert len(e) == 2, f"expected a two-element connection, got {e!r}"
        out.append([min(e), max(e)])
    return sorted(out)


# Components among all n servers using every connection except index `skip`.
def components(n, conns, skip):
    p = list(range(n))

    def find(x):
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x

    for i, (a, b) in enumerate(conns):
        if i != skip:
            p[find(a)] = find(b)
    return sum(1 for v in range(n) if find(v) == v)


# Brute force: a connection is critical if removing it increases the component count.
def brute_force(n, conns):
    base = components(n, conns, -1)
    return normalize([c for i, c in enumerate(conns) if components(n, conns, i) > base])


# Random connected simple graph on n vertices with m edges (n-1 <= m <= n(n-1)/2).
def random_connected(n, m):
    edges = []
    seen = set()

    def add(a, b):
        if a > b:
            a, b = b, a
        if a == b or (a, b) in seen:
            return False
        seen.add((a, b))
        edges.append([a, b])
        return True

    for v in range(1, n):
        add(rand_int(0, v - 1), v)  # a random spanning tree
    while len(edges) < m:
        add(rand_int(0, n - 1), rand_int(0, n - 1))
    return edges


def test_examples():
    # A triangle 0-1-2 with a tail 1-3: only the tail edge is critical.
    assert normalize(criticalConnections(4, [[0, 1], [1, 2], [2, 0], [1, 3]])) == [[1, 3]]
    # A path: every edge is critical.
    assert normalize(criticalConnections(4, [[0, 1], [1, 2], [2, 3]])) == [[0, 1], [1, 2], [2, 3]]


@pytest.mark.parametrize(
    "n, conns, expected",
    [
        (2, [[0, 1]], [[0, 1]]),
        (2, [[1, 0]], [[0, 1]]),
        (3, [[0, 1], [1, 2], [2, 0]], []),
        (6, [[0, 1], [1, 2], [2, 0], [3, 4], [4, 5], [5, 3], [2, 3]], [[2, 3]]),
        (7, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0], [0, 5], [3, 6]], [[0, 5], [3, 6]]),
        (3, [[2, 1], [1, 0]], [[0, 1], [1, 2]]),
    ],
    ids=[
        "n = 2 with a single connection",
        "n = 2 with the pair given as (1, 0)",
        "a triangle has no critical connection",
        "two triangles joined by one edge",
        "a long cycle with a pendant vertex on each side",
        "the answer may list either orientation of a pair",
    ],
)
def test_edge_cases(n, conns, expected):
    assert normalize(criticalConnections(n, conns)) == expected


def test_randomized_vs_brute_force():
    for trial in range(300):
        n = rand_int(2, 12)
        max_m = n * (n - 1) // 2
        m = rand_int(n - 1, min(max_m, n + 5))
        edges = random_connected(n, m)
        rng().shuffle(edges)
        for e in edges:
            if rand_int(0, 1):
                e.reverse()
        assert normalize(criticalConnections(n, edges)) == brute_force(n, edges), (
            f"trial {trial}, n = {n}, connections = {edges}"
        )


# The Large graph, built once per test; returns (n, connections, expected critical connections).
def make_large():
    # 2*10^4 servers, 6*10^4 connections, all distinct. A tree of blocks: single vertices, or groups of
    # 3..30 vertices wired as a cycle plus distinct extra chords (no connection inside a group is critical).
    # Groups are joined by single connections, mostly in a long chain; those are exactly the critical ones.
    n, target = 20_000, 60_000
    units = []
    nxt = 0
    while nxt < n:
        s = 1 if rand_int(0, 9) < 4 else rand_int(3, 30)
        s = min(s, n - nxt)
        if s == 2:
            s = 1  # a 2-vertex group would need a repeated connection
        units.append(list(range(nxt, nxt + s)))
        nxt += s
    edges = []
    seen = set()

    def add(a, b):
        if a > b:
            a, b = b, a
        if a == b or (a, b) in seen:
            return False
        seen.add((a, b))
        edges.append((a, b))
        return True

    multi = []
    for i, u in enumerate(units):
        k = len(u)
        if k >= 3:
            for j in range(k):
                add(u[j], u[(j + 1) % k])
            multi.append(i)
    critical = []
    for i in range(1, len(units)):
        parent = rand_int(max(0, i - 4), i - 1) if i % 3 == 0 else i - 1  # a long chain with short side branches
        a = units[parent][rand_int(0, len(units[parent]) - 1)]
        b = units[i][rand_int(0, len(units[i]) - 1)]
        assert add(a, b)
        critical.append((a, b))
    while len(edges) < target:
        u = units[multi[rand_int(0, len(multi) - 1)]]
        add(u[rand_int(0, len(u) - 1)], u[rand_int(0, len(u) - 1)])
    assert len(edges) == target

    perm = list(range(n))
    rng().shuffle(perm)
    conns = [[perm[a], perm[b]] for a, b in edges]
    expected = normalize([[perm[a], perm[b]] for a, b in critical])
    rng().shuffle(conns)
    return n, conns, expected


# The deliberate recursion lesson: the DFS is thousands of levels deep, so a recursive DFS fails here.
def test_large_input():
    n, conns, expected = make_large()
    with assert_fast(2.0):
        raw = criticalConnections(n, conns)
    got = normalize(raw)
    assert len(got) == len(expected)
    assert got == expected
