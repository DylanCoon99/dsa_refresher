# Approach: ways[i] = ways for the first i characters; the last piece is one digit (1..9) or two digits (10..26).
# Key insight: a '0' is only ever the second digit of "10" or "20", so each transition checks its own piece.
# Time: O(n)  Space: O(1)
# Brute force: recursion over every cut position without a cache, exponential time.
def numDecodings(s: str) -> int:
    prev, cur = 0, 1  # ways[i - 2] (none yet), ways[i - 1] = ways[0] = 1
    for i, ch in enumerate(s):
        nxt = 0
        if ch != "0":
            nxt += cur  # last piece is the single digit s[i]
        if i > 0 and "10" <= s[i - 1 : i + 1] <= "26":
            nxt += prev  # last piece is the two digits s[i - 1..i]
        prev, cur = cur, nxt
    return cur
