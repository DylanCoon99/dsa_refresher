# Approach: pointers at both ends; if the sum is too large move the right one in, if too small move the left one in.
# Key insight: sortedness means a too-large sum can only be fixed by moving the right pointer, so the discarded element can never be in a valid pair.
# Time: O(n)  Space: O(1)
# Brute force: try every pair, O(n^2); or a hash map, O(n) space; or binary search per element, O(n log n).
def twoSum(numbers: list[int], target: int) -> list[int]:
    i, j = 0, len(numbers) - 1
    while i < j:
        s = numbers[i] + numbers[j]
        if s == target:
            return [i + 1, j + 1]
        if s < target:
            i += 1
        else:
            j -= 1
    return []
