import random


# Approach: random pivot, three-way partition into < / == / > groups; keep only the group that
#           contains index k, and stop as soon as k lands in the "equal" group.
# Key insight: handling the equal keys as their own group makes all-equal input finish in one pass.
# Time: O(n) expected  Space: O(1) extra
# Brute force: sort and return nums[k], O(n log n); a two-way partition degrades to O(n^2) on
#              all-equal input.
def quickselect(nums: list[int], k: int) -> int:
    gen = random.Random(987654321)
    lo, hi = 0, len(nums) - 1
    while True:  # invariant: the answer lies in nums[lo..hi] at sorted position k
        if lo == hi:
            return nums[lo]
        pivot = nums[gen.randint(lo, hi)]
        lt, i, gt = lo, lo, hi  # nums[lo:lt] < pivot, nums[lt:i] == pivot, nums[gt+1:hi+1] > pivot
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
        if k < lt:
            hi = lt - 1
        elif k > gt:
            lo = gt + 1
        else:
            return pivot
