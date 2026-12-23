# Approach: put all values in a set; only from a value x with x-1 absent (the start of a run)
#           walk upward through x+1, x+2, ... counting the run.
# Key insight: skipping non-starts means each element is visited at most twice, so the total work is O(n).
# Time: O(n) expected  Space: O(n)
# Brute force: from every element walk upward with set lookups (O(n^2)), or sort and scan (O(n log n)).
def longestConsecutive(nums: list[int]) -> int:
    values = set(nums)
    best = 0
    for x in values:
        if x - 1 in values:
            continue
        length = 1
        while x + length in values:
            length += 1
        best = max(best, length)
    return best
