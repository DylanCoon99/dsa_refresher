# Approach: two indices from the ends; skip non-alphanumerics, compare lowercase, move inward.
# Key insight: skipping junk in place avoids building a filtered copy.
# Time: O(n)  Space: O(1)
# Brute force: build the cleaned lowercase string, reverse it, and compare: O(n) time, O(n) space.
def isPalindrome(s: str) -> bool:
    i, j = 0, len(s) - 1
    while i < j:
        if not s[i].isalnum():
            i += 1
        elif not s[j].isalnum():
            j -= 1
        elif s[i].lower() != s[j].lower():
            return False
        else:
            i += 1
            j -= 1
    return True
