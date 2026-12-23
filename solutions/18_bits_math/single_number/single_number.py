# Approach: XOR all values together.
# Key insight: x ^ x == 0 and XOR is commutative and associative, so the pairs cancel.
# Time: O(n)  Space: O(1)
# Brute force: count occurrences with a hash map (O(n) time, O(n) space) or sort (O(n log n)).
def singleNumber(nums: list[int]) -> int:
    result = 0
    for x in nums:
        result ^= x  # negative ints XOR correctly: Python treats them as infinite two's complement
    return result
