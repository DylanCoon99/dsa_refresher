# Return answer where answer[i] is the product of every element of nums except nums[i].
# Do not use division. Every prefix and suffix product fits in a 32-bit int.
def productExceptSelf(nums: list[int]) -> list[int]:
    # TODO: implement

    # result[i] = nums[0:i] + nums[i + 1:]

    # prefixes[i]: product of all nums up until (not including) index i
    prefixes = []

    # suffixes[i]: product of all nums from i + 1 to the end of nums
    suffixes = []

    prod = 1
    i = 0
    while i < len(nums):
        prefixes.append(prod)
        prod *= nums[i]
        i += 1
    
    prod = 1
    j = len(nums) - 1
    while j >= 0:
        #suffixes = [prod] + suffixes
        suffixes.append(prod)
        prod *= nums[j]
        j -= 1

    result = []

    i = 0
    while i < len(nums):
        result.append(prefixes[i] * suffixes[len(nums) - 1 - i])
        i += 1

    return result
