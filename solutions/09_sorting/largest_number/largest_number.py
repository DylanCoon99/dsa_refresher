from functools import cmp_to_key


# Approach: sort the decimal strings with the comparator "a before b if a+b > b+a", then concatenate.
# Key insight: compare the two concatenation orders directly; value order and string order are both wrong.
# Time: O(n log n * L)  Space: O(n * L)
# Brute force: try all n! orderings and keep the largest concatenation.
def largestNumber(nums: list[int]) -> str:
    parts = [str(x) for x in nums]
    parts.sort(key=cmp_to_key(lambda a, b: -1 if a + b > b + a else (1 if a + b < b + a else 0)))
    if not parts or parts[0] == "0":  # the largest piece is 0, so everything is 0
        return "0"
    return "".join(parts)
