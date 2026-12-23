# Disjoint sets over 0..n-1 with path compression and union by rank or size.
# unite returns False if a and b were already connected (including a == b).
class UnionFind:
    def __init__(self, n: int) -> None:
        # add your own members here
        pass

    def find(self, x: int) -> int:
        # TODO: implement
        return -1

    def unite(self, a: int, b: int) -> bool:
        # TODO: implement
        return False

    def connected(self, a: int, b: int) -> bool:
        # TODO: implement
        return False

    def componentCount(self) -> int:
        # TODO: implement
        return 0

    def componentSize(self, x: int) -> int:
        # TODO: implement
        return 0
