# Approach: pointers at both ends; record the area, then move the pointer at the shorter wall inward.
# Key insight: the shorter wall caps the height, so keeping it while shrinking the width can only lose area; discarding it is safe.
# Time: O(n)  Space: O(1)
# Brute force: evaluate every pair, O(n^2).
def maxArea(height: list[int]) -> int:
    i, j, best = 0, len(height) - 1, 0
    while i < j:
        best = max(best, (j - i) * min(height[i], height[j]))
        if height[i] < height[j]:
            i += 1
        else:
            j -= 1
    return best
