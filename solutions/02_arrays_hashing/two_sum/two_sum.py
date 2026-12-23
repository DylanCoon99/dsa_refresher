# Approach: one pass; a dict from value to its earliest index answers
#           "have I already seen target - x?" in O(1).
# Key insight: remembering the values you've passed turns the inner search loop into a lookup.
# Time: O(n) average  Space: O(n)
# Brute force: check every pair i < j, O(n^2) time.
def twoSum(nums: list[int], target: int) -> list[int]:
    seen: dict[int, int] = {}
    for j, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], j]
        seen.setdefault(x, j)  # keep the earliest index for duplicates
    return []
