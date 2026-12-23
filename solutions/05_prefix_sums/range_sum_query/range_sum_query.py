# Approach: store prefix[i] = sum of the first i elements; the answer is prefix[right+1] - prefix[left].
# Key insight: a range sum is the difference of two prefix sums, so queries need no loop.
# Time: O(n) build, O(1) query  Space: O(n)
# Brute force: add up nums[left..right] for every query, O(n) per query.
class NumArray:
    def __init__(self, nums: list[int]):
        self._prefix = [0] * (len(nums) + 1)
        for i, x in enumerate(nums):
            self._prefix[i + 1] = self._prefix[i] + x

    def sumRange(self, left: int, right: int) -> int:
        return self._prefix[right + 1] - self._prefix[left]
