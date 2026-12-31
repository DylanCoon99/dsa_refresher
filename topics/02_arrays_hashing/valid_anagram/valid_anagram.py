# Return True if s and t are anagrams (same letters, same counts).
# Lowercase letters a-z only; either string may be empty.
def isAnagram(s: str, t: str) -> bool:

    s_dict = dict()
    t_dict = dict()

    for char in s:
        count = s_dict.get(char, 0)
        s_dict[char] = count + 1

    for char in t:
        count = t_dict.get(char, 0)
        t_dict[char] = count + 1


    return s_dict == t_dict
