# Approach: sort, then backtrack over candidate indices; recurse from the same index i to allow reuse.
# Key insight: never moving to a lower index makes {2,3} and {3,2} the same single path.
# Time: exponential in target / min(candidates), output-sensitive  Space: O(target / min) beyond the output
# Brute force: DP over sums holding the set of multisets for each total.
def combinationSum(candidates: list[int], target: int) -> list[list[int]]:
    c = sorted(candidates)
    out: list[list[int]] = []
    path: list[int] = []

    def rec(start: int, remaining: int) -> None:
        if remaining == 0:
            out.append(path[:])
            return
        for i in range(start, len(c)):
            if c[i] > remaining:
                break  # sorted: every later candidate is too big as well
            path.append(c[i])
            rec(i, remaining - c[i])  # i, not i + 1: reuse allowed
            path.pop()

    rec(0, target)
    return out
