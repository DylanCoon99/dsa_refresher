# Approach: fill answer[i] with the product of everything left of i, then sweep right to left
#           multiplying in a running product of everything right of i.
# Key insight: answer[i] = (product of the prefix before i) * (product of the suffix after i); no division needed.
# Time: O(n)  Space: O(1) extra (output excluded)
# Brute force: for each i multiply all other elements, O(n^2).
def productExceptSelf(nums: list[int]) -> list[int]:
    n = len(nums)
    ans = [1] * n
    for i in range(1, n):
        ans[i] = ans[i - 1] * nums[i - 1]
    right = 1
    for i in range(n - 1, -1, -1):
        ans[i] *= right
        right *= nums[i]
    return ans
