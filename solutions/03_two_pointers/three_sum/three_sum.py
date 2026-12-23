# Approach: sort; fix the smallest element i, then run opposite-direction pointers on the rest looking for sum -nums[i].
#           Skip equal values for i, and after each hit skip equal values on both pointers.
# Key insight: sorting makes Two Sum II an O(n) sweep, and skipping equal neighbours removes duplicate triplets without a set.
# Time: O(n^2)  Space: O(1) extra beyond the output
# Brute force: try all triples and put sorted triplets in a set: O(n^3) time.
def threeSum(nums: list[int]) -> list[list[int]]:
    nums.sort()
    n = len(nums)
    out: list[list[int]] = []
    for i in range(n - 2):
        if nums[i] > 0:
            break
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        lo, hi = i + 1, n - 1
        while lo < hi:
            s = nums[i] + nums[lo] + nums[hi]
            if s < 0:
                lo += 1
            elif s > 0:
                hi -= 1
            else:
                out.append([nums[i], nums[lo], nums[hi]])
                lo += 1
                hi -= 1
                while lo < hi and nums[lo] == nums[lo - 1]:
                    lo += 1
                while lo < hi and nums[hi] == nums[hi + 1]:
                    hi -= 1
    return out
