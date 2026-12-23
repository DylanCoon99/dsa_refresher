# A polynomial rolling hash over a fixed string.
#   RollingHash(s)    : O(n) preprocessing.
#   hash(pos, len)    : an int hash of s[pos:pos+len] in O(1); 0 <= len, pos + len <= len(s).
# The hash value of a string must depend only on its characters (not on where it sits in s,
# and not on which RollingHash object computed it), so equal substrings hash equal.
class RollingHash:
    def __init__(self, s: str):
        # TODO: implement
        pass

    def hash(self, pos: int, len: int) -> int:
        # TODO: implement
        return 0
