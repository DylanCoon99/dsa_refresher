# Approach: fill positions left to right; a used[] flag per input index marks what is already on the path.
# Key insight: choose an unused element, explore, then unmark it so the next sibling can reuse it.
# Time: O(n * n!)  Space: O(n) beyond the output
# Brute force: itertools.permutations over the sorted input (same asymptotic cost).
def permute(nums: list[int]) -> list[list[int]]:
    out: list[list[int]] = []
    path: list[int] = []
    used = [False] * len(nums)

    def rec() -> None:
        if len(path) == len(nums):
            out.append(path[:])
            return
        for i in range(len(nums)):
            if used[i]:
                continue
            used[i] = True
            path.append(nums[i])
            rec()
            path.pop()
            used[i] = False

    rec()
    return out
