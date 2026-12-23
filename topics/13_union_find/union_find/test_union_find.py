import pytest

from union_find import UnionFind
from dsa_helpers import rand_int, assert_fast


# Brute force: keep the edges that were united and answer by BFS over them.
class BruteGraph:
    def __init__(self, n):
        self.n = n
        self.adj = [[] for _ in range(n)]

    def add(self, a, b):
        self.adj[a].append(b)
        self.adj[b].append(a)

    def labels(self):
        label = [-1] * self.n
        nxt = 0
        for s in range(self.n):
            if label[s] != -1:
                continue
            label[s] = nxt
            queue = [s]
            for u in queue:
                for v in self.adj[u]:
                    if label[v] == -1:
                        label[v] = nxt
                        queue.append(v)
            nxt += 1
        return label


def test_examples():
    uf = UnionFind(5)
    assert uf.unite(0, 1) is True
    assert uf.unite(1, 2) is True
    assert uf.connected(0, 2) is True
    assert uf.componentCount() == 3
    assert uf.unite(2, 0) is False
    assert uf.componentSize(0) == 3
    assert uf.componentSize(3) == 1
    assert uf.unite(4, 4) is False


def test_fresh_structure():
    uf = UnionFind(4)
    assert uf.componentCount() == 4
    for i in range(4):
        assert uf.find(i) == i, f"find({i}) on a fresh structure"
        assert uf.componentSize(i) == 1
        assert uf.connected(i, i) is True
    assert uf.connected(0, 3) is False


def test_single_element():
    uf = UnionFind(1)
    assert uf.componentCount() == 1
    assert uf.find(0) == 0
    assert uf.unite(0, 0) is False
    assert uf.componentSize(0) == 1


def test_self_union_changes_nothing():
    uf = UnionFind(3)
    assert uf.unite(1, 1) is False
    assert uf.componentCount() == 3
    assert uf.componentSize(1) == 1
    assert uf.connected(0, 1) is False


def test_repeated_unions():
    uf = UnionFind(4)
    assert uf.unite(0, 1) is True
    assert uf.unite(0, 1) is False
    assert uf.unite(1, 0) is False
    assert uf.componentCount() == 3
    assert uf.unite(2, 3) is True
    assert uf.unite(1, 2) is True
    assert uf.unite(0, 3) is False
    assert uf.componentCount() == 1


def test_sizes_after_merges():
    uf = UnionFind(10)
    uf.unite(0, 1)
    uf.unite(2, 3)
    uf.unite(3, 4)
    assert uf.componentSize(1) == 2
    assert uf.componentSize(4) == 3
    assert uf.componentSize(9) == 1
    assert uf.unite(4, 0) is True  # sizes 3 and 2
    for x in (0, 1, 2, 3, 4):
        assert uf.componentSize(x) == 5
    assert uf.componentSize(5) == 1
    assert uf.componentCount() == 6
    uf.unite(5, 6)
    uf.unite(7, 8)
    uf.unite(6, 7)
    assert uf.unite(9, 8) is True  # a singleton joins a set of 4
    assert uf.componentSize(5) == 5
    assert uf.componentSize(9) == 5
    assert uf.unite(0, 9) is True  # 5 + 5
    assert uf.componentSize(6) == 10
    assert uf.componentCount() == 1


def test_find_is_a_consistent_representative():
    uf = UnionFind(8)
    uf.unite(0, 1)
    uf.unite(2, 3)
    uf.unite(1, 3)
    r = uf.find(0)
    for x in (0, 1, 2, 3):
        assert uf.find(x) == r, f"find({x}) differs from find(0)"
    assert uf.find(r) == r
    assert uf.find(4) == 4
    assert uf.find(4) != r


def test_randomized_vs_bfs_connectivity():
    # 1000 rounds x 100 operations = 10^5 operations on n = 50.
    n = 50
    for _ in range(1000):
        uf = UnionFind(n)
        g = BruteGraph(n)
        label = g.labels()
        for _ in range(100):
            a, b = rand_int(0, n - 1), rand_int(0, n - 1)
            kind = rand_int(0, 5)
            if kind <= 1:
                expect = label[a] != label[b]
                got = uf.unite(a, b)
                assert got is expect, f"unite({a}, {b}) returned {got!r}, expected {expect}"
                g.add(a, b)
                label = g.labels()
            elif kind <= 3:
                got = uf.connected(a, b)
                assert got is (label[a] == label[b]), f"connected({a}, {b}) returned {got!r}"
            elif kind == 4:
                size = label.count(label[a])
                got = uf.componentSize(a)
                assert got == size, f"componentSize({a}) returned {got}, expected {size}"
            else:
                comps = max(label) + 1
                got = uf.componentCount()
                assert got == comps, f"componentCount() returned {got}, expected {comps}"


@pytest.mark.parametrize("direction", [0, 1], ids=["unite(i, i+1)", "unite(i+1, i)"])
def test_large_input(direction):
    # A chain of 5·10^5 elements built with unite(i, i+1) (direction 0) or unite(i+1, i) (direction 1),
    # so that a solution with no heuristics linking in either fixed direction gets a path of length 5·10^5
    # in one of the two. Then 5·10^5 finds on element 0. Expected: one component of size n, the same root every time.
    n = 500_000
    uf = UnionFind(n)
    with assert_fast(2.0):
        if direction == 0:
            merged = sum(uf.unite(i, i + 1) for i in range(n - 1))
        else:
            merged = sum(uf.unite(i + 1, i) for i in range(n - 1))
        roots = [uf.find(0) for _ in range(n)]
    assert merged == n - 1
    assert uf.componentCount() == 1
    assert set(roots) == {roots[0]}, "find(0) returned different roots"
    assert uf.find(n - 1) == roots[0]
    assert uf.componentSize(0) == n
