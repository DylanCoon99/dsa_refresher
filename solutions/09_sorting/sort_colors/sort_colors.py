# Approach: Dutch national flag. Keep 0s in [0, lo), 1s in [lo, i), unknown in [i, hi], 2s after hi.
# Key insight: a value swapped in from the back is unexamined, so i must not advance past it.
# Time: O(n), one pass  Space: O(1)
# Brute force: count each color then rewrite (two passes), or any O(n log n) sort.
def sortColors(nums: list[int]) -> None:
    lo, i, hi = 0, 0, len(nums) - 1
    while i <= hi:
        if nums[i] == 0:
            nums[lo], nums[i] = nums[i], nums[lo]
            lo += 1
            i += 1
        elif nums[i] == 2:
            nums[i], nums[hi] = nums[hi], nums[i]
            hi -= 1
        else:
            i += 1
