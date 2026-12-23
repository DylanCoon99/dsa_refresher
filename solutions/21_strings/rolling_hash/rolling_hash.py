# Approach: prefix hashes H[i+1] = (H[i] * B + s[i]) mod M plus a table of powers of B;
#           hash(pos, len) = H[pos+len] - H[pos] * B^len (mod M).
# Key insight: H[pos+len] is the substring's hash shifted left by `len` digits plus the prefix's hash, so subtracting H[pos] * B^len leaves only the substring.
# Time: O(n) preprocessing, O(1) per query  Space: O(n)
# Brute force: recompute the hash of each queried substring character by character, O(len) per query.
class RollingHash:
    _BASE = 0x9E3779B97F4A7C15  # fixed, so equal strings hash equal in every object
    _MOD = (1 << 61) - 1  # a Mersenne prime

    def __init__(self, s: str):
        base, mod = self._BASE % self._MOD, self._MOD
        n = len(s)
        h = [0] * (n + 1)
        pw = [1] * (n + 1)
        for i, c in enumerate(s):
            h[i + 1] = (h[i] * base + ord(c) + 1) % mod  # +1: no digit is 0
            pw[i + 1] = pw[i] * base % mod
        self._h = h
        self._pw = pw

    def hash(self, pos: int, len: int) -> int:
        return (self._h[pos + len] - self._h[pos] * self._pw[len]) % self._MOD
