import random


# Approach: the k-th largest is index n - k in ascending order; select it with a random-pivot,
#           three-way-partition quickselect.
# Key insight: grouping keys equal to the pivot lets the search stop at once on all-equal input.
# Time: O(n) expected  Space: O(1) extra
# Brute force: sort descending and take index k - 1, O(n log n); a two-way partition is O(n^2)
#              on all-equal input.
def findKthLargest(nums: list[int], k: int) -> int:
    gen = random.Random(24680)
    lo, hi = 0, len(nums) - 1
    target = len(nums) - k
    while True:
        if lo == hi:
            return nums[lo]
        pivot = nums[gen.randint(lo, hi)]
        lt, i, gt = lo, lo, hi
        while i <= gt:
            x = nums[i]
            if x < pivot:
                nums[lt], nums[i] = x, nums[lt]
                lt += 1
                i += 1
            elif x > pivot:
                nums[i], nums[gt] = nums[gt], x
                gt -= 1
            else:
                i += 1
        if target < lt:
            hi = lt - 1
        elif target > gt:
            lo = gt + 1
        else:
            return pivot
