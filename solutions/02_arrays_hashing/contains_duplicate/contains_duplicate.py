# Approach: scan once, keeping a set of values seen so far; meeting a value already in it means a duplicate.
# Key insight: "have I seen this value?" is an O(1) set lookup, so no pair scan is needed.
# Time: O(n) expected  Space: O(n)
# Brute force: compare every pair, O(n^2) time (or sort first: O(n log n)).
def containsDuplicate(nums: list[int]) -> bool:
    seen: set[int] = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False
