# Approach: sort, backtrack over positions with start = i + 1 (each used once); at each level skip a
#           value equal to the previous one tried there, and stop once a candidate exceeds the remainder.
# Key insight: sorting makes equal values adjacent, so "skip if same as the previous sibling" removes repeats.
# Time: proportional to the distinct combinations explored  Space: O(n) beyond the output
# Brute force: enumerate all 2^n position subsets and dedupe with a set, O(n * 2^n).
def combinationSum2(candidates: list[int], target: int) -> list[list[int]]:
    c = sorted(candidates)
    out: list[list[int]] = []
    path: list[int] = []

    def rec(start: int, remaining: int) -> None:
        if remaining == 0:
            out.append(path[:])
            return
        for i in range(start, len(c)):
            if c[i] > remaining:
                break
            if i > start and c[i] == c[i - 1]:
                continue
            path.append(c[i])
            rec(i + 1, remaining - c[i])
            path.pop()

    rec(0, target)
    return out
