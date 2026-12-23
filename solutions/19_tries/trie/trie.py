# Approach: each node stands for a prefix; it holds a dict of children and an "is a word" flag.
#           insert/search/startsWith all walk one node per letter.
# Key insight: the path from the root IS the prefix, so prefix queries cost O(length) with no scan.
# Time: O(L) per operation  Space: O(total characters) nodes (a 26-slot list per node would trade memory for lookup speed)
# Brute force: keep a list of words and scan all of them per query, O(words * L).
class _Node:
    __slots__ = ("children", "is_word")

    def __init__(self) -> None:
        self.children: dict[str, _Node] = {}
        self.is_word = False


class Trie:
    def __init__(self) -> None:
        self._root = _Node()

    def insert(self, word: str) -> None:
        cur = self._root
        for ch in word:
            nxt = cur.children.get(ch)
            if nxt is None:
                nxt = cur.children[ch] = _Node()
            cur = nxt
        cur.is_word = True

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.is_word

    def startsWith(self, prefix: str) -> bool:
        return self._walk(prefix) is not None

    def _walk(self, s: str) -> _Node | None:
        cur = self._root
        for ch in s:
            cur = cur.children.get(ch)
            if cur is None:
                return None
        return cur
