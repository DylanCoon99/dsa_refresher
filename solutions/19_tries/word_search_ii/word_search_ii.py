# Approach: put all words in a trie, then DFS from every cell while descending the trie in step;
#           stop when the path is not a prefix of any word, and prune a trie branch once its words are found.
# Key insight: one board DFS guided by a trie tests all words at once and prunes dead prefixes early.
# Time: O(cells * 4 * 3^(L-1)) worst case, in practice only trie-prefix paths  Space: O(total word characters)
# Brute force: run a separate word-search DFS from every cell for every word.
def findWords(board: list[list[str]], words: list[str]) -> list[str]:
    end = "$"  # key holding the finished word; letters are never "$"
    root: dict = {}
    for w in words:
        node = root
        for ch in w:
            node = node.setdefault(ch, {})
        node[end] = w

    rows, cols = len(board), len(board[0])
    out: list[str] = []

    def dfs(parent: dict, r: int, c: int) -> None:
        ch = board[r][c]
        node = parent[ch]
        word = node.pop(end, None)  # report once, even if the list repeats it
        if word is not None:
            out.append(word)
        board[r][c] = "#"  # visited
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] in node:
                dfs(node, nr, nc)
        board[r][c] = ch
        if not node:  # nothing left below: prune the dead branch
            del parent[ch]

    for r in range(rows):
        for c in range(cols):
            if board[r][c] in root:
                dfs(root, r, c)
    return out
