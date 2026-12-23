# Approach: parent list with path compression in an iterative find; unite links the smaller tree under the larger (union by size) and tracks the component count.
# Key insight: compression flattens every path walked and union by size keeps trees shallow, so together a find costs inverse-Ackermann amortized.
# Time: O(alpha(n)) amortized per operation  Space: O(n)
# Brute force: no heuristics (parent[root(a)] = root(b)); a chain of n unions makes each find O(n), so n finds cost O(n^2).
class UnionFind:
    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.size = [1] * n
        self.count = n

    def find(self, x: int) -> int:
        parent = self.parent
        root = x
        while parent[root] != root:
            root = parent[root]
        while parent[x] != root:  # second pass: point every node on the path at the root
            parent[x], x = root, parent[x]
        return root

    def unite(self, a: int, b: int) -> bool:
        a = self.find(a)
        b = self.find(b)
        if a == b:
            return False
        if self.size[a] < self.size[b]:
            a, b = b, a
        self.parent[b] = a
        self.size[a] += self.size[b]
        self.count -= 1
        return True

    def connected(self, a: int, b: int) -> bool:
        return self.find(a) == self.find(b)

    def componentCount(self) -> int:
        return self.count

    def componentSize(self, x: int) -> int:
        return self.size[self.find(x)]
