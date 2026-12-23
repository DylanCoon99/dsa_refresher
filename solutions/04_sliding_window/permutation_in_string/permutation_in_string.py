# Approach: slide a window of length |s1| over s2, keeping 26 letter counts of the window minus those of s1;
#           track how many of the 26 differences are non-zero and answer True when none are.
# Key insight: sliding by one changes only two counters, so the "is this a permutation?" test is O(1) per step.
# Time: O(|s1| + |s2|)  Space: O(1)
# Brute force: sort (or count) each |s1|-long window of s2 and compare with s1, O(|s2| * |s1| log |s1|).
def checkInclusion(s1: str, s2: str) -> bool:
    m, n = len(s1), len(s2)
    if m > n:
        return False
    diff = [0] * 26
    nonzero = 0

    def bump(ch: str, delta: int) -> None:
        nonlocal nonzero
        i = ord(ch) - ord("a")
        if diff[i] == 0:
            nonzero += 1
        diff[i] += delta
        if diff[i] == 0:
            nonzero -= 1

    for i in range(m):
        bump(s1[i], -1)
        bump(s2[i], +1)
    if nonzero == 0:
        return True
    for i in range(m, n):
        bump(s2[i], +1)
        bump(s2[i - m], -1)
        if nonzero == 0:
            return True
    return False
