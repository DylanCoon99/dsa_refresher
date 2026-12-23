# Approach: a boundary index `store` marks the end of the "< pivot" prefix; scan once and swap each
#           smaller value into position `store`.
# Key insight: the prefix [0, store) is an invariant, so one pass and swaps are enough, with no extra list.
# Time: O(n)  Space: O(1)
# Brute force: build two new lists (< pivot, >= pivot) and concatenate: O(n) time but O(n) space; or sort, O(n log n).
def partitionAround(nums: list[int], pivot: int) -> int:
    store = 0
    for i in range(len(nums)):
        if nums[i] < pivot:
            nums[store], nums[i] = nums[i], nums[store]
            store += 1
    return store
