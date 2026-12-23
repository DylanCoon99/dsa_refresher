# Approach: pointers at both ends with a running maximum for each side; always advance the side whose bar is lower
#           and add (that side's max - current height).
# Key insight: the water above a bar is fixed by the smaller of the two side maxima, so the side with the smaller bar is already decided.
# Time: O(n)  Space: O(1)
# Brute force: for each bar scan left and right for the maxima, O(n^2); or precompute prefix/suffix max lists, O(n) space.
def trap(height: list[int]) -> int:
    i, j = 0, len(height) - 1
    left_max = right_max = total = 0
    while i < j:
        if height[i] < height[j]:
            left_max = max(left_max, height[i])
            total += left_max - height[i]
            i += 1
        else:
            right_max = max(right_max, height[j])
            total += right_max - height[j]
            j -= 1
    return total
