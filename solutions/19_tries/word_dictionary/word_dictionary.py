# Approach: a trie of the words; search recurses over (node, position), and a '.' tries every child.
# Key insight: a wildcard turns the single trie walk into a DFS that branches only at the dots.
# Time: addWord O(L); search O(L) without dots, worst case bounded by the number of trie nodes
# Space: O(total characters)
# Brute force: scan every stored word against the pattern, O(words * L) per search.
class _Node:
    __slots__ = ("children", "is_word")

    def __init__(self) -> None:
        self.children: dict[str, _Node] = {}
        self.is_word = False


class WordDictionary:
    def __init__(self) -> None:
        self._root = _Node()

    def addWord(self, word: str) -> None:
        cur = self._root
        for ch in word:
            nxt = cur.children.get(ch)
            if nxt is None:
                nxt = cur.children[ch] = _Node()
            cur = nxt
        cur.is_word = True

    def search(self, pattern: str) -> bool:
        return self._dfs(self._root, pattern, 0)

    def _dfs(self, node: _Node, p: str, i: int) -> bool:
        if i == len(p):
            return node.is_word
        if p[i] == ".":
            return any(self._dfs(c, p, i + 1) for c in node.children.values())
        nxt = node.children.get(p[i])
        return nxt is not None and self._dfs(nxt, p, i + 1)
