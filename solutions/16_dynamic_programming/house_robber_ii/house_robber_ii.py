# Approach: in a circle, houses 0 and n - 1 are never both taken, so solve the straight-line problem
#           twice (without the last house, without the first) and take the larger; n == 1 is special.
# Key insight: breaking the circle at the forbidden pair leaves two independent line problems.
# Time: O(n)  Space: O(1)
# Brute force: try every subset with no two circular neighbours, O(2^n) time.
def _line(nums: list[int]) -> int:
    skip, take = 0, 0
    for x in nums:
        skip, take = take, max(take, skip + x)
    return take


def rob(nums: list[int]) -> int:
    if len(nums) == 1:
        return nums[0]
    return max(_line(nums[:-1]), _line(nums[1:]))
