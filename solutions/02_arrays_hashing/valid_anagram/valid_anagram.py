# Approach: if the lengths differ, answer False; otherwise count letters of s up and of t down
#           and check that no counter goes negative.
# Key insight: anagrams are exactly the strings with identical letter-count vectors.
# Time: O(n)  Space: O(1)
# Brute force: sort both strings and compare, O(n log n).
def isAnagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    cnt = [0] * 26
    for c in s:
        cnt[ord(c) - ord("a")] += 1
    for c in t:
        i = ord(c) - ord("a")
        cnt[i] -= 1
        if cnt[i] < 0:
            return False
    return True
