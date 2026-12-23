# Approach: sort, then backtrack with a start index; at each level skip a value equal to the one just tried.
# Key insight: after sorting, taking the second copy of a value without the first only re-creates a subset.
# Time: O(n * 2^n)  Space: O(n) beyond the output
# Brute force: all 2^n bitmasks, sort each subset, dedupe through a set.
def subsetsWithDup(nums: list[int]) -> list[list[int]]:
    c = sorted(nums)
    out: list[list[int]] = []
    path: list[int] = []

    def rec(start: int) -> None:
        out.append(path[:])
        for i in range(start, len(c)):
            if i > start and c[i] == c[i - 1]:
                continue  # same value already tried at this level
            path.append(c[i])
            rec(i + 1)
            path.pop()

    rec(0)
    return out
