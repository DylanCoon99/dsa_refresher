# Approach: a read index scans the list; a write index marks the end of the unique prefix.
#           Copy an element only when it differs from the last kept one.
# Key insight: in a sorted list duplicates are adjacent, so comparing with the last kept value is enough.
# Time: O(n)  Space: O(1)
# Brute force: delete each duplicate from the list as found (O(n^2) shifting), or copy into a set/new list (O(n) space).
def removeDuplicates(nums: list[int]) -> int:
    if not nums:
        return 0
    write = 1
    for read in range(1, len(nums)):
        if nums[read] != nums[write - 1]:
            nums[write] = nums[read]
            write += 1
    return write
