# A Fenwick tree (binary indexed tree) over positions 0..n-1, all initially 0.
# The public API is 0-indexed; convert to 1-indexed inside.
class FenwickTree:
    def __init__(self, n: int) -> None:
        # TODO: set up your fields here
        pass

    # Add `delta` (possibly negative) to position i.
    def add(self, i: int, delta: int) -> None:
        # TODO: implement
        pass

    # Sum of positions 0..i inclusive. prefixSum(-1) == 0.
    def prefixSum(self, i: int) -> int:
        # TODO: implement
        return 0

    # Sum of positions l..r inclusive (l <= r).
    def rangeSum(self, l: int, r: int) -> int:
        # TODO: implement
        return 0
