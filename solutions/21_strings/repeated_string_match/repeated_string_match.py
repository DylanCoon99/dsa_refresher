# Approach: build a repeated just past len(b) characters (the smallest k with k*len(a) >= len(b)); if b is not inside, try one more copy; else -1.
# Key insight: b can start anywhere in the first copy of a, so it needs at most one copy more than ceil(len(b) / len(a)).
# Time: O(|b| * (|a| + |b|)) with the built-in substring search; O(|a| + |b|) if the search is KMP  Space: O(|a| + |b|)
# Brute force: keep appending a and searching, with no principled stopping point.
def repeatedStringMatch(a: str, b: str) -> int:
    k = -(-len(b) // len(a))  # ceil(len(b) / len(a)) copies are the fewest that are long enough
    rep = a * k
    if b in rep:
        return k
    if b in rep + a:
        return k + 1
    return -1
