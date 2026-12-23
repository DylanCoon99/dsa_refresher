# Approach: ok[i] = "the first i characters can be split into words"; ok[i] holds if some word w ends at i
#           and ok[i - len(w)] holds. Words are tried via a set of the words' lengths.
# Key insight: only the end position matters for what comes next, so there are n states, not exponentially many splits.
# Time: O(n * W * L) for W words of length <= L (each compare is O(L))  Space: O(n + total word length)
# Brute force: recursion that tries every word at every position without a cache, exponential time.
def wordBreak(s: str, wordDict: list[str]) -> bool:
    words = set(wordDict)
    lengths = sorted({len(w) for w in words})
    n = len(s)
    ok = [True] + [False] * n
    for i in range(1, n + 1):
        for L in lengths:
            if L > i:
                break
            if ok[i - L] and s[i - L : i] in words:
                ok[i] = True
                break
    return ok[n]
