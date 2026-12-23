# Approach: use each word's sorted letters as a canonical key in a dict from key to group.
# Key insight: anagrams share a canonical form, so grouping is one dict pass instead of pairwise comparison.
# Time: O(n * L log L)  Space: O(n * L)
# Brute force: compare each word's sorted form with every existing group, O(n * groups * L log L).
def groupAnagrams(strs: list[str]) -> list[list[str]]:
    groups: dict[str, list[str]] = {}
    for w in strs:
        groups.setdefault("".join(sorted(w)), []).append(w)
    return list(groups.values())
