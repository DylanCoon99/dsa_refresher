# Return True if any value appears at least twice in nums.
def containsDuplicate(nums: list[int]) -> bool:
    s = set()
    for n in nums:
        if n in s:
            return True
        s.add(n)

    return False
