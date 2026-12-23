# Approach: backtrack with a start index; record the path at every node, then extend with later elements.
# Key insight: recording at every node (not only at leaves) and only moving forward yields each subset once.
# Time: O(n * 2^n)  Space: O(n) beyond the output
# Brute force: iterate all 2^n bitmasks (same asymptotic cost).
def subsets(nums: list[int]) -> list[list[int]]:
    out: list[list[int]] = []
    path: list[int] = []

    def rec(start: int) -> None:
        out.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])
            rec(i + 1)
            path.pop()

    rec(0)
    return out
